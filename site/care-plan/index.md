---
title: "Website care plan with accessibility monitoring | Jeiperd"
description: "Website care plan from US$79/month: daily backups with tested restores, staging updates with rollback, weekly axe scans and an EN/ES report. See the plans."
url: "https://n09-plan-cuidado-web.vercel.app/care-plan/"
lang: "en"
updated: "2026-12-04"
---

## What happens every month

- Daily backups stored off the web server; once a month one is restored in a staging copy and checked page by page.
- Updates go to staging first. If something breaks there, production isn't touched. If production breaks after updating, it's rolled back to the previous backup automatically.
- Uptime and TLS checks; weekly accessibility scan (axe, WCAG 2.2 AA) of your key templates; passive security and DMARC checks.
- A one-page monthly report in plain language, in English or Spanish.

## Plans

### Basic

**US$79**/month

- Daily off-server backups, restore tested every month
- Updates in staging first, with automatic rollback
- Uptime and TLS checks
- Weekly accessibility scan (axe, WCAG 2.2 AA) of key templates
- Passive security and DMARC check
- Monthly plain-language report (EN/ES)
- 30 minutes of changes

### Plus

**US$129**/month

- Everything in Basic
- 2 hours of changes a month
- Fixes for new accessibility issues found by the scan
- Checkout script inventory (integrity module)

### Pro

**US$199**/month

- Everything in Plus
- 4 hours of changes a month
- Quarterly manual accessibility check (keyboard and screen reader) of key flows
- Response within 8 business hours

One-time setup: US$150.

## What's not included

- 24/7 coverage: alerts are handled Monday–Friday, 08:00–18:00 (UTC-4).
- Penetration testing or port scans: only passive checks, with your authorization.
- Redesigns, content writing or hosting fees.
- Guarantees: the plan lowers risk; automated accessibility scans find only part of the issues.

## Checkout integrity module (Plus and Pro)

An inventory of the scripts on your payment pages, with a written reason for each, a report-only CSP and alerts when a new script appears. Mostly useful for stores with their own checkout; if you redirect to Stripe or PayPal, PCI's script requirements generally don't apply (PCI SSC FAQ 1588). Not a PCI assessment. [PCI SSC FAQ 1588](https://www.pcisecuritystandards.org/faqs/1588/)

## See it working

Multi-site dashboard

- [Sample monthly report (PDF, English)](https://n09-plan-cuidado-web.vercel.app/muestras/informe-demo-en.pdf)
- [Informe de ejemplo (PDF, español)](https://n09-plan-cuidado-web.vercel.app/muestras/informe-demo-es.pdf)
- [Multi-site dashboard](https://n09-plan-cuidado-web.vercel.app/muestras/panel.html)
- [Technical case study (PP26)](https://pp26-plan-cuidado-web.vercel.app/)

## Contract

[Care plan agreement (EN/ES)](https://n09-plan-cuidado-web.vercel.app/docs/CONTRATO.md)

## Questions

### Only WordPress?

WordPress is where most of this is automated today. Other sites (Next.js, static) get backups, monitoring, accessibility and security checks; updates depend on how the site is built.

### Where are the backups?

Outside your web server, encrypted, for 30 days. You can ask for any of them.

### What if my site goes down at night?

There's no 24/7 coverage, and I say so up front. Alerts are handled from 08:00 (UTC-4) on business days; Pro answers within 8 working hours.

### How much does a monthly website care plan with accessibility monitoring cost?

Basic is US$79 a month, Plus US$129 a month and Pro US$199 a month, with a one-time setup of US$150.

### What does the US$79 Basic website care plan include?

Daily off-server backups with a restore tested every month, updates in staging first with automatic rollback, uptime and TLS checks, a weekly axe WCAG 2.2 AA scan of key templates, passive security and DMARC checks, a monthly EN/ES report and 30 minutes of changes.

### What happens if a WordPress plugin update breaks my site while I'm on a care plan?

Updates go to staging first, so if one breaks there, production isn't touched. If production breaks after updating, it is rolled back to the previous backup automatically; on the demo site that took 63.0 seconds.

### Does the website care plan fix accessibility issues or only report them?

Basic reports them through the weekly scan. Plus and Pro include fixes for new issues the scan finds, and Pro adds a quarterly manual keyboard and screen reader check of key flows. Automated scans find only part of the issues.

### Is the checkout script inventory a PCI assessment for my online store?

No, it is not a PCI assessment. It is an inventory of the scripts on your payment pages with a reason for each, a report-only CSP and alerts for new scripts, included in Plus and Pro. If you redirect to Stripe or PayPal, PCI's script requirements generally don't apply.

### Does a website care plan include penetration testing, redesigns or hosting?

No. Security checks are passive only and done with your authorization; penetration tests, port scans, redesigns, content writing and hosting fees are not included.

### What do I get in the Plus website care plan at US$129 a month that Basic doesn't have?

Everything in Basic plus 2 hours of changes a month, fixes for new accessibility issues the weekly scan finds, and the checkout script inventory module.

### What does the Pro care plan at US$199 a month add over Plus?

4 hours of changes a month, a quarterly manual accessibility check of key flows with keyboard and screen reader, and a first response within 8 business hours.

### What is the one-time US$150 setup fee for in a website care plan?

It is charged once when the plan starts, on top of the monthly fee, to get your site into the backup, staging, monitoring and reporting cycle.

### How fast will you respond to a problem on each care plan?

On business days, Monday to Friday 08:00 to 18:00 UTC-4: first response within 48 hours on Basic, 24 hours on Plus and 8 working hours on Pro.

### Do unused change hours in a website care plan roll over to the next month?

No. The 30 minutes, 2 hours or 4 hours of changes are per month and don't accumulate.

### What does extra work cost if I go over the change hours in my care plan?

Extra work is US$45 an hour, and it is only done with your approval first.

### Can I cancel a monthly website care plan at any time?

Yes, the plan is monthly and either side can cancel with 30 days' notice.

### What happens to my site and backups when I cancel the care plan?

You receive the latest backup and all my access to your site is removed.

### How long are the website backups kept?

30 days, encrypted and stored outside your web server.

### Why test a backup restore every month instead of just making backups?

Because a backup you've never restored may not work when you need it. Each month one is restored in a staging copy and checked page by page; on the demo site the restore took 1.17 minutes with the same pages and posts.

### What is a staging site, and why should WordPress updates go there first?

Staging is a private copy of your site. Updating it first shows whether a plugin or theme update breaks something before your visitors ever see it.

### Are major WordPress theme or framework upgrades included in the care plan?

No. Major version changes, such as moving to a new theme framework, are quoted separately; regular updates are included.

### What access do you need to my website and hosting for the care plan?

A dedicated administrator account with MFA and, where possible, server, SFTP or hosting panel access. Credentials are shared only through a password manager.

### What does the weekly accessibility scan in the care plan check?

An automated axe scan against WCAG 2.2 AA on your key templates, such as the home page, product or service pages and forms. It catches part of the issues, not all of them.

### Why can new accessibility problems appear after my site already passed an audit?

Every plugin, theme or content update can change the markup. A new button without a label or a contrast change can undo past work, which is why the scan runs every week.

### Does an automated accessibility scan with axe find every WCAG problem?

No. Automated tools find only part of the issues; things like keyboard flow or screen reader experience need a person, which is why Pro adds a quarterly manual check.

### What does WCAG 2.2 add compared with WCAG 2.1?

WCAG 2.2 keeps 2.1 and adds criteria such as focus not obscured, minimum target size, dragging alternatives, consistent help, redundant entry and accessible authentication, and it drops 4.1.1 Parsing.

### What does the passive security check on my website look at?

Uptime, TLS, security headers, files that are publicly exposed and DMARC, without attacking the site. On the demo site it found 5 missing headers and 2 exposed files.

### What is the difference between a passive security check and a penetration test?

A passive check only looks at what the site already shows publicly, like headers, certificates and exposed files. A penetration test actively tries to break in, and it isn't part of the care plan.

### Why does a website care plan check DMARC if it's about email?

Because your domain is used for both. DMARC tells mail providers what to do with messages that fake your domain, and a broken or missing record makes spoofing easier.

### What does the uptime and TLS monitoring warn me about?

That the site is down, or that its HTTPS certificate has a problem or is about to expire. Alerts are handled within coverage hours.

### What does the monthly website care report look like?

One page in plain language, in English or Spanish, covering backups and the restore test, updates, uptime, accessibility and security findings. Sample reports in both languages are on the page as PDFs.

### I manage several client sites. Is there a view of all of them in one place?

Yes, there is a multi-site dashboard; you can open a demo of it from the page.

### Is the demo site in the care plan log a real client?

No. Clínica Veterinaria Sosúa is a demo WordPress site; the log shows a real maintenance cycle run on it on 2026-12-02, not client data.

### What did a real update cycle on the demo WordPress site look like?

The restore was tested in 1.17 minutes, one update that broke staging never reached production, one that broke production rolled back in 63.0 seconds, and a normal update went staging, test, production.

### How do you know if an update broke the live site?

After each update production gets a smoke test. If it fails, the site goes back to the backup taken just before the update.

### Do I need a care plan if my site was just audited for accessibility or had a security fix?

That's when it pays off most: the hard part after an audit or fix is keeping it that way, because each plugin or theme update can undo it. The plan watches for that every week.

### Who is the checkout script inventory useful for?

Mostly for stores that run their own checkout, such as custom WooCommerce or Magento. If your store redirects to Stripe or PayPal for payment, it is much less relevant.

### What do PCI DSS 4.0 requirements 6.4.3 and 11.6.1 ask about payment page scripts?

In short, 6.4.3 asks to inventory and justify scripts on payment pages and confirm they're authorized, and 11.6.1 asks to detect unauthorized changes to those pages. Your QSA or processor decides how they apply to you.

### What does PCI SSC FAQ 1588 say about stores that redirect to Stripe or PayPal?

It clarified that stores fully redirecting to the processor are generally not subject to the payment page script requirements, and stores using the processor's iframe can rely on the processor's confirmation.

### What is a report-only Content Security Policy, and why start with it?

It is a CSP that reports which scripts would be blocked without blocking anything. Starting there shows what your checkout really loads before any rule can break a payment.

### What happens when a new script appears on my checkout page?

You get an alert. Each script on the payment pages has a written reason, so a new or changed one stands out and can be justified or removed.

### Does the care plan include writing content or redesigning my website?

No. Content writing and redesigns are outside the plan; the monthly change hours cover small edits.

### Is web hosting included in the monthly care plan price?

No. Hosting fees and software licenses are paid separately by you.

### Can a care plan prevent every hack or outage?

No. The plan lowers the risk with tested backups, staged updates and weekly checks, but no plan can prevent every incident.

### Is the website care plan legal advice on accessibility laws like the ADA?

No. It is technical maintenance and monitoring; it doesn't include legal advice. For legal questions, talk to a lawyer.

### What liability do you take on under the website care plan agreement?

It is limited to the fees paid in the 3 months before a claim, with no indirect damages. You keep your own copies of your content too.

### Can I read the care plan contract before I sign up?

Yes. The agreement is published on the page in English and Spanish; it is a template to review with your lawyer.

### How do I pay for the website care plan?

Through a secure Creem checkout on the page: the US$150 setup and the monthly plan. Creem is the merchant of record and handles tax and invoices.

### Can I get the website care reports and support in Spanish?

Yes. Reports and communication are available in Spanish or English, whichever your team prefers.

### Is a care plan worth it compared with turning on WordPress auto-updates?

Auto-updates apply changes straight to the live site. The plan tests them in staging first, rolls back automatically if production breaks, and adds tested backups and weekly accessibility and security checks.

### Where can I see the technical details of how the care plan automation works?

In the PP26 technical case study linked from the page, which runs the full cycle on the demo WordPress site.

### What are exposed files on a website, and why do they matter?

They are files reachable by anyone that shouldn't be public, such as old backups, logs or config files. They can leak information an attacker can use, so the passive check flags them.

### Do you need my permission before running security checks on my site?

Yes. The contract records that you own or control the site and authorize the passive checks; nothing beyond that is run.

## Buy

Secure checkout by Creem (merchant of record: it handles tax and invoices). Items marked “50% deposit” are paid twice: when we start and on delivery. Anything quoted separately is paid with a link sent with your quote.

- [Website care plan · setup · US$150](https://www.creem.io/payment/prod_6Wzq4Uqwpcn2kM5jOEYWcD)
- [Website care plan · Basic · US$79/month](https://www.creem.io/payment/prod_5dkM2SV4eoQmEe5S8zFbfb)
- [Website care plan · Plus · US$129/month](https://www.creem.io/payment/prod_3iSJAW8AEVgmAzKOoaiFXX)
- [Website care plan · Pro · US$199/month](https://www.creem.io/payment/prod_qhrgKFquKDPHLj7N1HjQJ)

## Contact

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Book 15 minutes](https://cal.com/viralclip-studio/15min)
