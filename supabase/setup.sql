-- Estúdio Guiado de Vídeo: estrutura do banco (cole no Supabase, em SQL Editor, e clique em Run)
-- Pode ser executado mais de uma vez sem causar erro.

-- 1. Perfis: um por usuário, com o saldo de créditos
create table if not exists public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  email text,
  creditos integer not null default 5 check (creditos >= 0),
  created_at timestamptz not null default now()
);
alter table public.profiles enable row level security;
drop policy if exists "ver proprio perfil" on public.profiles;
create policy "ver proprio perfil" on public.profiles
  for select to authenticated using (id = (select auth.uid()));
-- só leitura: ninguém altera o próprio saldo pelo site
grant select on public.profiles to authenticated;

-- 2. Projetos: cada vídeo em andamento
create table if not exists public.projetos (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  nome text not null default 'Sem título',
  dados jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);
alter table public.projetos enable row level security;
drop policy if exists "ver proprios projetos" on public.projetos;
drop policy if exists "criar proprios projetos" on public.projetos;
drop policy if exists "editar proprios projetos" on public.projetos;
drop policy if exists "apagar proprios projetos" on public.projetos;
create policy "ver proprios projetos" on public.projetos
  for select to authenticated using (user_id = (select auth.uid()));
create policy "criar proprios projetos" on public.projetos
  for insert to authenticated with check (user_id = (select auth.uid()));
create policy "editar proprios projetos" on public.projetos
  for update to authenticated using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
create policy "apagar proprios projetos" on public.projetos
  for delete to authenticated using (user_id = (select auth.uid()));
grant select, insert, update, delete on public.projetos to authenticated;
create index if not exists projetos_user_idx on public.projetos (user_id, updated_at desc);

-- 3. Ao criar uma conta, cria o perfil com 5 créditos de teste
create or replace function public.criar_perfil()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  insert into public.profiles (id, email) values (new.id, new.email);
  return new;
end;
$$;
revoke all on function public.criar_perfil() from public, anon, authenticated;
drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function public.criar_perfil();

-- 4. Desconta 1 crédito do usuário logado (usada pela API depois de gerar o roteiro)
create or replace function public.consumir_credito()
returns integer
language plpgsql
security definer
set search_path = ''
as $$
declare restante integer;
begin
  update public.profiles
     set creditos = creditos - 1
   where id = (select auth.uid()) and creditos > 0
  returning creditos into restante;
  if restante is null then
    raise exception 'sem_creditos';
  end if;
  return restante;
end;
$$;
revoke all on function public.consumir_credito() from public, anon;
grant execute on function public.consumir_credito() to authenticated;

-- 5. Contas que já existiam antes deste roteiro ganham perfil também
insert into public.profiles (id, email)
select id, email from auth.users
on conflict (id) do nothing;
