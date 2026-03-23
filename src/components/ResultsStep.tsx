"use client";

import { motion } from "framer-motion";
import type { Perfume } from "@/data/types";

const MOOD_CARD_BG: Record<string, string[]> = {
  warm: [
    "from-amber-50 to-orange-50",
    "from-rose-50 to-amber-50",
    "from-orange-50 to-yellow-50",
    "from-stone-100 to-amber-50",
    "from-red-50 to-orange-50",
  ],
  fresh: [
    "from-emerald-50 to-teal-50",
    "from-sky-50 to-cyan-50",
    "from-green-50 to-emerald-50",
    "from-teal-50 to-cyan-50",
    "from-blue-50 to-sky-50",
  ],
  dark: [
    "from-gray-800 to-gray-900",
    "from-gray-700 to-gray-800",
    "from-gray-800 to-gray-900",
    "from-gray-700 to-gray-800",
    "from-gray-800 to-gray-900",
  ],
  bright: [
    "from-rose-50 to-pink-50",
    "from-fuchsia-50 to-rose-50",
    "from-violet-50 to-fuchsia-50",
    "from-pink-50 to-red-50",
    "from-amber-50 to-rose-50",
  ],
};

interface ResultsStepProps {
  results: Perfume[];
  moodId: string;
  moodLabel: string;
  occasionLabel: string;
  intensityLabel: string;
  onRestart: () => void;
  onShare: () => void;
}

export default function ResultsStep({
  results,
  moodId,
  moodLabel,
  occasionLabel,
  intensityLabel,
  onRestart,
  onShare,
}: ResultsStepProps) {
  const isDark = moodId === "dark";
  const cardBgs = MOOD_CARD_BG[moodId] || MOOD_CARD_BG.warm;

  return (
    <div className="min-h-[100dvh] px-4 py-24 md:py-28">
      <div className="max-w-5xl mx-auto">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
          className="text-center mb-16"
        >
          <p className="text-emerald-600 text-xs tracking-[0.25em] uppercase font-medium mb-6">
            Your scent world
          </p>
          <h1 className="font-display text-3xl md:text-5xl lg:text-6xl italic mb-4 text-gray-900">
            {results.length > 0
              ? "We found your feeling"
              : "This path is still blooming"}
          </h1>
          <p className="text-gray-600 text-sm md:text-base">
            {moodLabel} &middot; {occasionLabel} &middot; {intensityLabel}
          </p>
        </motion.div>

        {/* Results */}
        {results.length > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 md:gap-8 mb-16">
            {results.map((perfume, i) => {
              const bg = cardBgs[i % cardBgs.length];
              const textClass = isDark ? "text-gray-50" : "text-gray-900";
              const subtextClass = isDark ? "text-gray-400" : "text-gray-600";
              const chipBg = isDark ? "bg-white/10" : "bg-gray-900/5";

              return (
                <motion.div
                  key={perfume.id}
                  initial={{ opacity: 0, y: 40 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.6, delay: 0.15 * i }}
                  className="group"
                >
                  <div
                    className={`bg-gradient-to-br ${bg} rounded-lg overflow-hidden border ${isDark ? "border-gray-700" : "border-gray-100"}`}
                  >
                    {/* Image placeholder area */}
                    <div className="aspect-[4/3] relative flex items-end p-6 md:p-8">
                      <div
                        className={`absolute top-8 right-8 w-24 h-24 rounded-full ${
                          isDark ? "bg-white/5" : "bg-emerald-500/5"
                        }`}
                      />
                      <div
                        className={`absolute top-16 right-16 w-16 h-16 rounded-full ${
                          isDark ? "bg-white/5" : "bg-emerald-500/5"
                        }`}
                      />
                      <div
                        className={`absolute bottom-12 left-8 w-32 h-1 ${
                          isDark ? "bg-white/10" : "bg-emerald-500/10"
                        }`}
                      />
                    </div>

                    {/* Info */}
                    <div className="p-6 md:p-8 pt-0">
                      <p
                        className={`text-[10px] tracking-[0.3em] uppercase ${subtextClass} mb-1 font-medium`}
                      >
                        {perfume.brand}
                      </p>
                      <h2
                        className={`font-display text-xl md:text-2xl ${textClass} mb-3`}
                      >
                        {perfume.name}
                      </h2>

                      <p
                        className={`${textClass} text-sm md:text-base italic leading-relaxed mb-4`}
                      >
                        &ldquo;{perfume.vibeText}&rdquo;
                      </p>

                      <p
                        className={`${subtextClass} text-xs mb-4 leading-relaxed`}
                      >
                        {perfume.description}
                      </p>

                      {/* Notes */}
                      <div className="flex flex-wrap gap-1.5 mb-4">
                        {perfume.notes.top
                          .split(",")
                          .slice(0, 3)
                          .map((note) => (
                            <span
                              key={note}
                              className={`text-[10px] tracking-wider uppercase ${subtextClass} ${chipBg} px-2 py-0.5 rounded-full`}
                            >
                              {note.trim()}
                            </span>
                          ))}
                      </div>

                      {/* Season + price */}
                      <div className="flex items-center justify-between">
                        <div className="flex gap-2">
                          {perfume.seasons.slice(0, 2).map((s) => (
                            <span
                              key={s}
                              className={`text-[10px] tracking-wider uppercase ${subtextClass}`}
                            >
                              {s}
                            </span>
                          ))}
                        </div>
                        <span className={`text-xs ${subtextClass}`}>
                          {perfume.priceRange}
                        </span>
                      </div>
                    </div>
                  </div>
                </motion.div>
              );
            })}
          </div>
        ) : (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 0.8, delay: 0.3 }}
            className="text-center py-16"
          >
            <p className="text-gray-600 text-lg mb-2">
              No exact matches for this combination yet.
            </p>
            <p className="text-gray-600 text-sm">
              Try a different path — the journey is the discovery.
            </p>
          </motion.div>
        )}

        {/* Actions */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ duration: 0.6, delay: 0.6 }}
          className="flex flex-col sm:flex-row items-center justify-center gap-4"
        >
          <button
            onClick={onRestart}
            className="px-8 py-3 border border-gray-200 rounded-lg text-sm tracking-wide text-gray-900 hover:bg-gray-50 hover:border-emerald-200 transition-all duration-300 cursor-pointer"
          >
            Try another path
          </button>
          <button
            onClick={onShare}
            className="px-8 py-3 bg-emerald-600 text-white rounded-lg text-sm tracking-wide hover:bg-emerald-700 transition-colors duration-300 cursor-pointer"
          >
            Share results
          </button>
        </motion.div>
      </div>
    </div>
  );
}
