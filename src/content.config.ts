import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const guides = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/guides' }),
  schema: z.object({
    slug: z.string(),
    title: z.string(),
    seoTitle: z.string().optional(),
    description: z.string(),
    cluster: z.string(),
    clusterSlug: z.string(),
    order: z.number(),
    published: z.string(),
    updated: z.string(),
    readingMinutes: z.number(),
  }),
});

const reports = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/reports' }),
  schema: z.object({
    slug: z.string(),
    title: z.string(),
    seoTitle: z.string().optional(),
    description: z.string(),
    topic: z.string(),
    order: z.number(),
    published: z.string(),
    updated: z.string(),
    readingMinutes: z.number(),
  }),
});

export const collections = { guides, reports };
