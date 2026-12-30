import type { NextConfig } from 'next';

const config: NextConfig = {
  transpilePackages: ['@caffemap/types', '@caffemap/validation'],
};

export default config;
