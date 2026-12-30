import {defineConfig} from "vite"; import react from "@vitejs/plugin-react";
export default defineConfig({base:"/ClauseCheck/",plugins:[react()],server:{proxy:{"/api":"http://localhost:8000"}}});
