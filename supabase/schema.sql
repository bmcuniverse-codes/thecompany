-- Run once in Supabase SQL editor; safe to rerun. All application tables are private.
create table if not exists public.bmc_site (id text primary key, draft jsonb not null, published jsonb not null, revisions jsonb not null default '[]'::jsonb, updated_at timestamptz default now());
create table if not exists public.bmc_admins (user_id uuid primary key references auth.users(id) on delete cascade, role text not null check(role in ('owner','editor','manager')));
create table if not exists public.bmc_leads (id uuid primary key, created_at timestamptz not null default now(), form text not null, data jsonb not null, status text not null default 'New' check(status in ('New','Reviewing','Contacted','Quoted','Won','Lost')), assigned text not null default '', follow_up date, notes text not null default '');
create table if not exists public.bmc_media (id uuid primary key, created_at timestamptz not null default now(), name text not null, url text not null, alt text not null default '', size bigint not null);
create table if not exists public.bmc_events (id uuid primary key, created_at timestamptz not null default now(), actor text not null, action text not null);
create index if not exists bmc_leads_status_date on public.bmc_leads(status,created_at desc);
alter table public.bmc_site enable row level security;
alter table public.bmc_admins enable row level security;
alter table public.bmc_leads enable row level security;
alter table public.bmc_media enable row level security;
alter table public.bmc_events enable row level security;
revoke all on public.bmc_site,public.bmc_admins,public.bmc_leads,public.bmc_media,public.bmc_events from anon,authenticated;
grant all on public.bmc_site,public.bmc_admins,public.bmc_leads,public.bmc_media,public.bmc_events to service_role;
insert into storage.buckets(id,name,public,file_size_limit,allowed_mime_types) values('bmc-media','bmc-media',true,8388608,array['image/png','image/jpeg','image/webp','image/gif']) on conflict(id) do nothing;
-- No public writes. Only uploaded public marketing assets belong in this bucket.
-- Create the owner in Authentication > Users, then run:
-- insert into public.bmc_admins(user_id,role) select id,'owner' from auth.users where email='YOUR_EMAIL' on conflict(user_id) do update set role=excluded.role;
