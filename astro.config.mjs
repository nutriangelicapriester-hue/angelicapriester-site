// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://angelicapriester.com.br',
  trailingSlash: 'never',
  build: { format: 'file' },
  integrations: [sitemap()],
});
