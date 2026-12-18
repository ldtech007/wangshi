import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Static output, no adapter: Cloudflare Pages serves the built dist/ directly.
export default defineConfig({
  site: 'https://wangshi.ldtiger.com',
  output: 'static',
  integrations: [sitemap()],
});
