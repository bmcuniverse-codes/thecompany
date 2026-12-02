# BMC Pinnacle Tech — website + Admin Studio (v2.0)

**Build what’s next.** An original, responsive technology and creative agency website, content management system and lightweight enquiry CRM. Built for BMC Pinnacle Tech with Bada Muiz Chika (BMC) as founder/CEO. This is source code, not a live deployment.

## v2 redesign and upgrade instructions

This release updates the public site against the supplied Codmify and Enyata screenshots without copying their brand. It removes decorative slash labels and numbered visual markers. The full-height homepage has a white logo, a black/deep-green circuit gradient, scroll-linked hero scaling, an icon-only mobile navigation toggle, and a direction-aware header (hide on downward scrolling, reveal on upward scrolling). Most sections replay fade-in on re-entry; the logo strip is static. Project and leadership carousels use native horizontal scroll snap with a partial next card on mobile, and keyboard/arrow navigation. Portfolio cards and portraits use object-fit contain. The footer uses the original icon silhouette as a subtle watermark. WhatsApp uses an inline icon with restrained bobbing, only when a valid configured number is present. Motion respects reduced-motion preferences.

**If you already used v1:** stop your local server. Back up `.data`, `.env.local` and the old source folder (for Supabase also back up your database). Extract v2 into a new folder and copy your existing `.env.local` and `.data` into it, or point the environment at the existing database. Run:

```bash
npm run upgrade:v2
npm run preview
```

The upgrade script backs up the existing site JSON to a private local file, updates the draft's brand defaults, adds missing FAQ/team records and home logo/FAQ sections, and preserves other existing content, CRM, uploads and published content. Review the upgraded draft in Studio and click Publish website. The new renderer applies immediately to published data, so test on a staging copy before production deployment. The script does not reset your content to the fresh-install seed; old customised text/section ordering remains yours to review. Keep backup JSON out of version control. For a fresh installation, skip the upgrade command.

**Fill in the remaining real assets in Studio:**

- Pages → Home → Logos: edit repeating items with each organisation/product name and uploaded image URL; the section remains hidden until a logo is entered. Logos are rendered in grayscale; separate logo sections may be added for products and clients.
- Projects: five starter entries remain hidden until approved. Enter title, one image, short and full description, live HTTPS URL, and mark visible. Every published project appears on the homepage carousel and portfolio page. No project-specific page or gallery is exposed.
- Team: edit the founder and four hidden profile records. Upload photos, enter name and position, and add social links (label e.g. LinkedIn, Instagram or X and URL). Mark visible and publish. No invented names or portraits are supplied.
- Navigation: add real social links for the footer. Theme Studio: set the WhatsApp number in international format, contact details, logo URLs, spacing and colors. The floating button is intentionally absent until a number is provided.
- FAQs: fifteen editable questions are seeded, covering technologies, scope, timeline, ownership, deposit, support and other practical concerns. Review proposed answers before publication.

## 1. Start locally — Windows Git Bash

Install Node.js 22 LTS (minimum 20.12 for the preview environment-file loader; use 22). Extract the ZIP to a normal folder, open Git Bash in that folder, then run:

```bash
node -v
npm -v
node scripts/setup-demo.mjs your-email@example.com 'Choose-A-Long-Password-123'
npm run preview
```

Replace the example email and password with your own; use a unique password. The setup script creates `.env.local` with a random signing secret, and will not overwrite an existing file. You may also copy `.env.example` to `.env.local` and fill it manually. The demo server is dependency-free; you do **not** need `npm install` to try the application locally. Keep the terminal running. Visit:

- Public website: **http://localhost:3000/**
- Admin Studio: **http://localhost:3000/admin**
- Project enquiry: **http://localhost:3000/hire-us**

Sign in using the email/password you set. Stop the server with Ctrl+C. Demo data is stored in `.data/store.json` and uploads in `.data/media/`; back up that folder to preserve local changes. Do not deploy or expose demo mode publicly. Do not commit `.env.local` or `.data`. Starting a fresh demo requires stopping the server and renaming `.data` (this does not migrate its content to Supabase).

## 2. Run the Next.js application

The Next.js App Router catch-all route delegates to the same server-rendered HTML application engine as the dependency-free preview. Custom CSS is used instead of Tailwind, to keep the preview independent of a package installation. The package specifies Next 16 / React 19 compatible ranges; the resolved dependencies and production build must be verified on your machine.

```bash
npm install
npm test
npm run dev
```

Open the same URLs. For the production build after configuring Supabase:

```bash
npm run build
npm start
```

The demo is disabled for production login by default. Do not set `BMC_ALLOW_DEMO_PRODUCTION` on any public deployment. No `node_modules`, build cache, package lock or credentials are included. Commit your newly generated `package-lock.json` once installation and build pass. Run `npm audit` and review findings before deployment.

## 3. Connect Supabase (production)

1. Create a Supabase project. In its SQL Editor, run the entire `supabase/schema.sql`. This creates private content, lead, admin, media metadata and activity tables with RLS enabled, and a public **marketing image** bucket. Do not use this bucket for confidential data.
2. In Authentication → Users, create your owner account with a strong password. Disable open public sign-ups if they are not needed. Grant the account an owner role using SQL (replace the email):

```sql
insert into public.bmc_admins(user_id,role)
select id,'owner' from auth.users where email='YOUR_EMAIL'
on conflict(user_id) do update set role=excluded.role;
```

3. Configure `.env.local` with your Supabase project URL, anon key, service-role key, random signing secret, and public site URL:

```dotenv
BMC_MODE=supabase
SUPABASE_URL=https://YOUR-PROJECT.supabase.co
SUPABASE_ANON_KEY=YOUR_ANON_KEY
SUPABASE_SERVICE_ROLE_KEY=YOUR_SERVICE_ROLE_KEY
BMC_SESSION_SECRET=YOUR_RANDOM_64_HEX_CHARACTER_SECRET
SITE_URL=https://YOUR-ACTUAL-DOMAIN
```

Generate a secret in Git Bash with `node -e "console.log(require('crypto').randomBytes(32).toString('hex'))"`. Keep the service-role key and signing secret strictly server-side; never use a `NEXT_PUBLIC_` prefix for them. Production sessions require HTTPS (the cookie is Secure); configure and test on an HTTPS deployment, not plain HTTP localhost. The initial site row is seeded automatically on the first database-backed request. Local demo changes are not automatically migrated; make edits in your real Studio or implement an audited data migration.

Additional staff accounts: create each user in Supabase Authentication and then run `npm run admin:grant -- staff@example.com editor` or `npm run admin:grant -- staff@example.com manager`. Owner: content and CRM; editor: content and publishing; manager: CRM only. Role is checked against the database on every production admin request. Remove a role in `bmc_admins` to revoke access. There is no in-app user invitation or MFA interface yet.

## 4. Deploy to Vercel

Create a private repository, push the extracted source after running local quality checks, and import the repository into Vercel. Framework preset: Next.js. Add the production environment variables above to Vercel; set `SITE_URL` to your actual HTTPS deployment or custom domain. Deploy and connect your domain in Vercel. Test the public home, services, sitemap, admin login, form submission and CRM on the deployed site. No hosting, database account or domain was created by this package. The live Supabase/Vercel integration has not been executed in the development environment.

Optional email notifications: set `RESEND_API_KEY`, `NOTIFICATION_FROM` (verified sender) and `NOTIFICATION_TO`. On enquiry submission the server attempts a generic notification without sending client contact details. The enquiry is saved even if the email provider fails. Email delivery is not tested here.

## 5. Using Admin Studio

- **Overview:** published page/service counts, new and open enquiries; quick links.
- **Page builder:** create, duplicate or delete pages, edit slugs and SEO, toggle visibility, add and edit sections, reorder using up/down, duplicate and remove. Section options include hero, strip, split, services, projects, team, FAQ, testimonials, features, process, stats, pricing, gallery, timeline, logo/cards, form, contact, image, video, text, CTA and posts. Some are variations of a shared card renderer rather than unique layouts.
- **Collections:** services, projects, leadership/team, testimonials, insights/posts, FAQs and forms. Create/edit/reorder/delete. Service and insight detail URLs are generated from their slugs. Project detail routes have been removed; the public portfolio has one image, title, description and live link per card. Homepage projects use a horizontal carousel and link to the portfolio. The founder and four unpublished editable team records are seeded. Team records accept profile photos, roles and social links.
- **Forms:** edit fields visually or use advanced JSON. Field types: text, email, telephone, date, number, URL, textarea, multi-select service/checkbox, select. Name must be unique and lowercase snake case. Required values and option membership are checked server-side. Insert a form section on a page with its form slug. File attachments are not supported.
- **Media:** upload public images (PNG/JPEG/WebP/GIF, up to 8 MB in local engine; hosted request limits may be lower), copy URLs, edit library alt-text metadata. Rendered image alt text uses the associated content title; per-use alt text, file replacement/deletion, folders, private storage and video/document upload are not implemented. Videos may be linked by HTTPS in video sections.
- **Navigation:** edit header/footer/social links with visual list controls. Flat links only; nested menus are not included. Use internal `/page-slug` or `https://...` links.
- **Theme Studio:** editable dark/light presets, color tokens, font, spacing, radius, animation, logo URLs, social share image, contact details, announcements, maintenance mode and Search Console verification. Choose contrasting colors. The v2 default visual direction is black, white and deep forest green, with a monochrome header logo. The fixed dark hero, dark portfolio/team panels and white content panels intentionally remain distinct; theme tokens affect buttons, spacing and selected controls rather than repainting every panel.
- **Publishing:** saving changes updates the draft only. Use Preview draft to inspect a page (preview navigation links lead to live pages), then Publish website to make the entire draft live. Last 10 previous published snapshots are retained; restore one into draft, then publish. No scheduling or per-page separate publication. A single JSON document means multiple editors may overwrite one another; coordinate edits until optimistic concurrency is added.
- **Enquiries CRM:** view enquiries immediately, filter/search, open details, update pipeline (New, Reviewing, Contacted, Quoted, Won, Lost), set assignee text and follow-up date, internal notes, email/WhatsApp shortcuts and CSV export. This is an inbox/light CRM, not a full sales automation system. Follow-up dates are stored, not automatic reminders. The production list is capped at 1,000 rows per table; add pagination before high-volume use.
- **Activity:** owner can see mutation events. It is not a comprehensive immutable security audit trail.

## 6. Brand files

`public/brand/` contains original uploaded WebP, traced white and black full SVG logos and PNGs, original-color variants for dark/light backgrounds, monochrome and colored icon marks, app icon and a 1200×630 social share image. `public/favicon.ico` contains 16, 32 and 48 px favicon variants. The site references the actual vector logo, animated icon loader, favicon, Apple touch icon, web manifest and Open Graph image. SVGs are vector contours traced from the supplied low-resolution image; they approximate the original geometry, not an official master vector file. The generated graphics do not invent a founder portrait. Optional logo regeneration script `scripts/brand.py` requires Python, Pillow, NumPy, OpenCV and CairoSVG; assets are already generated, so this is not required to run the website.

## 7. Launch checklist — content and operations

- Replace placeholder email, phone/WhatsApp, social links, actual domain and contact details in Studio. No contact address was invented.
- Upload five approved team portraits, names, roles and social links; only the confirmed founder name and title are public initially. Confirm service offerings and default budget ranges.
- Five proposed project entries (Nesty Gadgets, Liquor Plug, Ekoonpoint Entertainment, Church SMS System, Delux) are hidden drafts until you approve factual copy, client permission, screenshots and links. No fake completed-work claims, testimonials or client statistics are published.
- Legal pages (Privacy, Terms, Refund, Cookies) are intentionally hidden pending actual policy review. Write approved policies before publishing or accepting real enquiries. Review privacy, data retention/deletion, Nigerian legal obligations and consent wording with qualified advisers. The current consent checkbox is not a complete compliance program.
- Check all links, responsive layouts, brand colors, forms, permission roles and metadata. Test real database and storage persistence, backup/restore, notifications and a full production build. Configure platform-level rate limiting and abuse protection, data retention and monitoring. The built-in rate limiter is per process and not a distributed production control. Use a separate staging Supabase project.
- Configure a production session lifecycle, MFA and incident response appropriate to your deployment; the app uses signed eight-hour sessions and database role revocation, not full per-device session revocation. Do not use demo credentials or publish secrets.

## 8. Phase coverage and known limits

| Phase | Delivery status |
|---|---|
| 1 — Foundation & design | Implemented in shared renderer: public pages, responsive CSS, branded SVG loader, direction-aware nav, repeatable motion, metadata. |
| 2 — CMS & Admin Studio | Implemented core: login, roles, draft/publish, structured page editor, theme and media, navigation. No freeform canvas or drag-and-drop layout editor. |
| 3 — Business content | Implemented collections, detail routes, founder and editable FAQs/insights. Real portfolio assets, testimonials and legal copy need approval. |
| 4 — Lead generation & CRM | Implemented dynamic form editor and enquiry pipeline, filters, notes, assignment, follow-up date, export; optional untested email integration. |
| 5 — Advanced | Partial: SEO, sitemap, maintenance, revisions, activity, light/dark presets, visual list editor. Not included: full visitor analytics, scheduled publishing, notification centre, campaign popups, automated follow-ups, custom scripts, full media DAM, integrations UI, 2FA and advanced session management. |
| 6 — Deployment | Deployment configuration and SQL supplied; local shared-engine tests pass. Production install/build and live infrastructure not verified. |

## 9. Quality checks

```bash
npm test
node --check lib/server.mjs
node --check public/site.js
# After package installation:
npm run build
```

The supplied automated tests exercise the actual application request handler using an isolated local store: public pages and metadata, auth and CSRF, private drafts, publish/restore, required enquiry fields and lead storage, CRM edits and CSV export, roles, image uploads and admin pages. They do not validate live Supabase, Vercel, external emails, distributed load or browser rendering. The eight automated tests pass, including v2 markup, project route removal, team social links and service icon persistence. Chromium navigation was attempted but blocked by the environment; visual layout and animation behaviour have not been browser-verified. The Next.js production build and live Supabase remain unverified.

## 10. Source map

- `app/[[...path]]/route.js` — Next.js entry point
- `lib/seed.mjs` — initial site content and form definitions
- `lib/render.mjs` — public HTML renderer and SEO
- `lib/admin.mjs` — Admin Studio screens
- `lib/server.mjs` — application routes, form processing, mutation authorization and CRM
- `lib/auth.mjs` — auth, signed session and CSRF
- `lib/store.mjs` — local JSON / Supabase REST adapters and uploads
- `public/site.css`, `public/site.js` — responsive visual system and controls
- `supabase/schema.sql` — database setup
- `scripts/preview.mjs`, `scripts/setup-demo.mjs`, `scripts/grant.mjs` — setup and local preview
- `tests/core.test.mjs` — automated regression tests

**Version note:** This is a working local core implementation and production integration source, not a claim that every advanced item from the original roadmap is completed or that the site has been launched.
