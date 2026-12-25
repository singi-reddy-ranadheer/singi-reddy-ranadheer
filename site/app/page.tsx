"import React from 'react';
import { motion } from 'framer-motion';
import { Terminal, Cpu, Zap, Github, Linkedin, ExternalLink, ShieldAlert, Car, Film, Sparkles } from 'lucide-react';
import projectsData from '../../projects.json';

export default function PortfolioHome() {
  return (
    <main className="min-h-screen bg-[#050711] text-slate-100 px-4 sm:px-8 py-12 max-w-6xl mx-auto">
      {/* Hero Section */}
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8 }}
        className="border border-cyan-500/30 rounded-2xl p-8 bg-[#0b1022]/80 backdrop-blur shadow-2xl relative overflow-hidden mb-12"
      >
        <div className="absolute -right-20 -top-20 w-96 h-96 bg-purple-600/10 rounded-full blur-3xl pointer-events-none" />
        <div className="flex items-center justify-between mb-6 border-b border-slate-800 pb-4">
          <div className="flex items-center space-x-2">
            <span className="w-3 h-3 rounded-full bg-rose-500 inline-block" />
            <span className="w-3 h-3 rounded-full bg-amber-500 inline-block" />
            <span className="w-3 h-3 rounded-full bg-emerald-500 inline-block" />
            <span className="text-xs text-slate-400 font-mono ml-2">ricky@multiverse-terminal: ~</span>
          </div>
          <span className="text-xs text-cyan-400 font-mono font-bold animate-pulse">● ONLINE // V3.2</span>
        </div>

        <h1 className="text-4xl sm:text-6xl font-extrabold font-mono tracking-tight mb-4 bg-gradient-to-r from-white via-cyan-200 to-cyan-400 bg-clip-text text-transparent">
          Ranadheer Reddy
        </h1>
        <p className="text-cyan-400 font-mono text-lg mb-6">
          AI/ML &amp; Full-Stack Developer // Builder &amp; Explorer
        </p>

        <p className="text-slate-300 max-w-3xl leading-relaxed mb-8 font-sans">
          Welcome to my digital universe. I build practical software systems, experiment with AI agents, and explore the intersection of full-stack engineering, shonen anime, Marvel cosmic themes, and high-performance automotive design.
        </p>

        <div className="flex flex-wrap gap-4 font-mono">
          <a href="https://github.com/singi-reddy-ranadheer" target="_blank" rel="noreferrer" className="flex items-center space-x-2 bg-slate-900 border border-slate-700 hover:border-cyan-400 px-4 py-2 rounded-lg text-sm transition">
            <Github className="w-4 h-4 text-cyan-400" />
            <span>GitHub</span>
          </a>
          <a href="https://www.linkedin.com/in/ranadheer-reddy-singi" target="_blank" rel="noreferrer" className="flex items-center space-x-2 bg-slate-900 border border-slate-700 hover:border-cyan-400 px-4 py-2 rounded-lg text-sm transition">
            <Linkedin className="w-4 h-4 text-cyan-400" />
            <span>LinkedIn</span>
          </a>
        </div>
      </motion.div>

      {/* Off-Duty Multiverse (Interests) */}
      <section className="mb-16">
        <h2 className="text-2xl font-mono font-bold mb-6 flex items-center space-x-2 text-purple-400">
          <Sparkles className="w-6 h-6" />
          <span>01 // OFF-DUTY MULTIVERSE</span>
        </h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <div className="border border-cyan-500/30 bg-[#0b1224] p-6 rounded-xl">
            <Film className="w-8 h-8 text-cyan-400 mb-3" />
            <h3 className="font-mono font-bold text-lg mb-2">Anime</h3>
            <p className="text-slate-400 text-sm">Bleach, Black Clover, Jujutsu Kaisen — energy, focus, and unstoppable momentum.</p>
          </div>
          <div className="border border-purple-500/30 bg-[#0c1020] p-6 rounded-xl">
            <Zap className="w-8 h-8 text-purple-400 mb-3" />
            <h3 className="font-mono font-bold text-lg mb-2">Marvel</h3>
            <p className="text-slate-400 text-sm">Cosmic themes, multiverses, and futuristic technological aesthetics.</p>
          </div>
          <div className="border border-emerald-500/30 bg-[#0b1420] p-6 rounded-xl">
            <Terminal className="w-8 h-8 text-emerald-400 mb-3" />
            <h3 className="font-mono font-bold text-lg mb-2">Hacking &amp; Tech</h3>
            <p className="text-slate-400 text-sm">Terminals, cybersecurity aesthetics, automation, and intelligent agents.</p>
          </div>
          <div className="border border-orange-500/30 bg-[#11121b] p-6 rounded-xl">
            <Car className="w-8 h-8 text-orange-400 mb-3" />
            <h3 className="font-mono font-bold text-lg mb-2">Automotive</h3>
            <p className="text-slate-400 text-sm">Supercar design, performance engineering, and night-drive culture.</p>
          </div>
        </div>
      </section>

      {/* Projects Armory */}
      <section className="mb-16">
        <h2 className="text-2xl font-mono font-bold mb-6 flex items-center space-x-2 text-cyan-400">
          <Cpu className="w-6 h-6" />
          <span>02 // PROJECT ARMORY</span>
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {projectsData.map((project: any, idx: number) => (
            <motion.div
              key={project.name}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: idx * 0.1 }}
              viewport={{ once: true }}
              className="border border-slate-800 bg-[#0b1022] rounded-xl p-6 hover:border-cyan-500/50 transition flex flex-col justify-between"
            >
              <div>
                <div className="flex items-center justify-between mb-3">
                  <h3 className="font-mono font-bold text-xl text-cyan-300">
                    {String(idx + 1).padStart(2, '0')} // {project.name}
                  </h3>
                  <span className="text-xs font-mono px-2.5 py-1 rounded bg-slate-800 text-cyan-400 border border-cyan-500/30">
                    {project.status}
                  </span>
                </div>
                <p className="text-slate-300 text-sm mb-4">{project.description}</p>
              </div>

              <div>
                <div className="flex flex-wrap gap-2 mb-6 font-mono text-xs">
                  {project.stack.map((tech: string) => (
                    <span key={tech} className="bg-slate-900 border border-slate-800 px-2 py-1 rounded text-slate-300">
                      {tech}
                    </span>
                  ))}
                </div>

                <div className="flex items-center space-x-4 font-mono text-xs">
                  <a
                    href={`https://github.com/singi-reddy-ranadheer/${project.repo}`}
                    target="_blank"
                    rel="noreferrer"
                    className="flex items-center space-x-1 text-cyan-400 hover:underline"
                  >
                    <span>SOURCE</span>
                    <ExternalLink className="w-3 h-3" />
                  </a>
                  {project.demo && (
                    <a
                      href={project.demo}
                      target="_blank"
                      rel="noreferrer"
                      className="flex items-center space-x-1 text-emerald-400 hover:underline"
                    >
                      <span>LIVE DEMO</span>
                      <ExternalLink className="w-3 h-3" />
                    </a>
                  )}
                </div>
              </div>
            </motion.div>
          ))}
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-slate-800 pt-8 text-center text-xs font-mono text-slate-500">
        <p>RANADHEER REDDY // MULTIVERSE PORTFOLIO 2026</p>
        <p className="mt-2">Built with Next.js, Tailwind CSS &amp; Framer Motion</p>
      </footer>
    </main>
  );
}
