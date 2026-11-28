/** Static export: every page is rendered at build time from dashboard/data/*.json */
const nextConfig = { output: "export", images: { unoptimized: true }, trailingSlash: true };
export default nextConfig;
