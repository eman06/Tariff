import { fileURLToPath } from "node:url";
/** Product frontend. Talks to the FastAPI backend at NEXT_PUBLIC_API_URL. */
const nextConfig = { outputFileTracingRoot: fileURLToPath(new URL(".", import.meta.url)) };
export default nextConfig;
