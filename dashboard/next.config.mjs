import { fileURLToPath } from "node:url";
/** Static export: every page is rendered at build time from dashboard/data/*.json */
const nextConfig = { output: "export", images: { unoptimized: true }, trailingSlash: true,
  outputFileTracingRoot: fileURLToPath(new URL(".", import.meta.url)) };
export default nextConfig;
