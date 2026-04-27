---
id: ex_oauth_app_config_shopify
kind: oauth_app_config
8f: F1_constrain
pillar: P09
title: Shopify OAuth App Configuration
version: 0.1.0
quality: 8.4
status: template
brand_placeholders:
  - BRAND_SHOPIFY_DOMAIN
  - BRAND_SHOPIFY_API_VERSION
tags: [commerce, template, distillation, shopify, oauth]
keywords: [oauth 2.0, admin api, custom app token, client_id, redirect_uri, access_token, scope, supabase secrets, nonce, csrf check]
density_score: 1.0
updated: "2026-04-17"
related:
  - ex-oauth-app-config-shopify
  - ex_integration_guide_shopify
  - ex-integration-guide-shopify
  - ex_oauth_app_config_bling
  - ex_oauth_app_config_meli
---

## Purpose

OAuth 2.0 app configuration for Shopify Admin API access — defines scopes, token storage, and the authorization flow for connecting `{{BRAND_SHOPIFY_DOMAIN}}` to backend services.

## When to Use

- First-time Shopify app installation requiring merchant authorization.
- Rotating Admin API tokens without re-installing the app.
- Documenting required OAuth scopes for security reviews and onboarding.

## App Configuration

| Field | Value |
|-------|-------|
| App type | Custom app (private) |
| API access | Admin API |
| Auth method | Custom app token (not OAuth code flow for private apps) |
| Token storage | Supabase secrets / `.env` |
| Token rotation | Manual (Shopify does not auto-rotate custom app tokens) |

> **Note**: For **public Shopify apps** (multi-merchant), use the full OAuth 2.0 authorization code flow below. For single-store private apps, skip to Token Storage.

## OAuth 2.0 Flow (Public Apps)

```
1. Redirect merchant to:
   https://{{BRAND_SHOPIFY_DOMAIN}}/admin/oauth/authorize
     ?client_id={SHOPIFY_CLIENT_ID}
     &scope={SCOPES}
     &redirect_uri={REDIRECT_URI}
     &state={NONCE}

2. Merchant approves → Shopify redirects to REDIRECT_URI with ?code=...&state=...

3. Validate state == nonce (CSRF check).

4. Exchange code for access token:
   POST https://{{BRAND_SHOPIFY_DOMAIN}}/admin/oauth/access_token
   Body: { client_id, client_secret, code }
   Response: { access_token, scope }

5. Store access_token in Supabase secrets.
```

## Required OAuth Scopes

| Scope | Permission |
|-------|-----------|
| `read_products` | Read product catalog |
| `write_products` | Create/update products |
| `read_inventory` | Read inventory levels |
| `write_inventory` | Update inventory quantities |
| `read_orders` | Read order data (optional, for reporting) |

Minimum required: `read_products, write_products, read_inventory, write_inventory`.

## Token Storage

| Token | Env Var | Storage |
|-------|---------|---------|
| Admin API token | `SHOPIFY_ADMIN_TOKEN` | Supabase Edge secrets |
| Client ID | `SHOPIFY_CLIENT_ID` | Supabase Edge secrets |
| Client secret | `SHOPIFY_CLIENT_SECRET` | Supabase Edge secrets |

```bash
supabase secrets set SHOPIFY_ADMIN_TOKEN=shpat_...
supabase secrets set SHOPIFY_CLIENT_ID=...
supabase secrets set SHOPIFY_CLIENT_SECRET=...
```

## Interface

| Input | Type | Description |
|-------|------|-------------|
| `SHOPIFY_ADMIN_TOKEN` | env secret | Custom app Admin API token |
| `SHOPIFY_CLIENT_ID` | env secret | OAuth app client ID |
| `SHOPIFY_CLIENT_SECRET` | env secret | OAuth app client secret |

| Output | Description |
|--------|-------------|
| Authenticated Shopify API calls | Via `X-Shopify-Access-Token` header |
| Merchant authorization | Completed OAuth flow |

## Brand Variables Used

| Variable | Purpose |
|----------|---------|
| `{{BRAND_SHOPIFY_DOMAIN}}` | Store's myshopify.com domain |
| `{{BRAND_SHOPIFY_API_VERSION}}` | Admin API version string |

## Example Usage

```typescript
// Shopify authenticated request
const shopifyFetch = (path: string, opts: RequestInit = {}) =>
  fetch(
    `https://${Deno.env.get('SHOPIFY_STORE_DOMAIN')}/admin/api/${Deno.env.get('SHOPIFY_API_VERSION')}${path}`,
    {
      ...opts,
      headers: {
        'X-Shopify-Access-Token': Deno.env.get('SHOPIFY_ADMIN_TOKEN')!,
        'Content-Type': 'application/json',
        ...(opts.headers ?? {}),
      },
    }
  );
```

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ex-oauth-app-config-shopify]] | sibling | 0.55 |
| [[ex_integration_guide_shopify]] | upstream | 0.51 |
| [[ex-integration-guide-shopify]] | upstream | 0.49 |
| [[ex_oauth_app_config_bling]] | sibling | 0.48 |
| [[ex_oauth_app_config_meli]] | sibling | 0.48 |
