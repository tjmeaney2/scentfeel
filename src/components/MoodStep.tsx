"use client";

import { motion } from "framer-motion";
import type { MoodDef } from "@/data/types";

const MOOD_VISUALS: Record<
  string,
  { bg: string; accent: string; icon: string }
> = {
  warm: {
    bg: "bg-gradient-to-br from-amber-50 to-orange-50",
    accent: "text-gray-900",
    icon: "bg-gradient-to-br from-amber-200 to-orange-300",
  },
  fresh: {
    bg: "bg-gradient-to-br from-emerald-50 to-teal-50",
    accent: "text-gray-900",
    icon: "bg-gradient-to-br from-emerald-200 to-teal-300",
  },
  dark: {
    bg: "bg-gradient-to-br from-gray-800 to-gray-900",
    accent: "text-gray-50",
    icon: "bg-gradient-to-br from-gray-600 to-gray-700",
  },
  bright: {
    bg: "bg-gradient-to-br from-rose-50 to-fuchsia-50",
    accent: "text-gray-900",
    icon: "bg-gradient-to-br from-rose-200 to-fuchsia-300",
  },
};

interface MoodStepProps {
  moods: Record<string, MoodDef>;
  onSelect: (moodId: string) => void;
}

export default function MoodStep({ moods, onSelect }: MoodStepProps) {
  const entries = Object.entries(moods);

  return (
    <div className="min-h-[100dvh] flex flex-col items-center justify-center px-4 py-24">
      <motion.p
        initial={{ opacity: 0, y: 10 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
        className="text-emerald-600 text-xs tracking-[0.25em] uppercase font-medium mb-6"
      >
        Step 1 of 3
      </motion.p>

      <motion.h1
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8, delay: 0.1 }}
        className="font-display text-4xl md:text-6xl lg:text-7xl text-center mb-4 italic text-gray-900"
      >
        How do you want to feel?
      </motion.h1>

      <motion.p
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ duration: 0.6, delay: 0.3 }}
        className="text-gray-600 text-base md:text-lg mb-16 text-center"
      >
        Choose the vibe that pulls you in
      </motion.p>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 md:gap-6 w-full max-w-3xl">
        {entries.map(([id, mood], i) => {
          const visual = MOOD_VISUALS[id] || MOOD_VISUALS.warm;
          return (
            <motion.button
              key={id}
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.2 + i * 0.1 }}
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
              onClick={() => onSelect(id)}
              className={`group relative overflow-hidden rounded-lg ${visual.bg} p-8 md:p-10 text-left cursor-pointer transition-shadow duration-300 hover:shadow-lg hover:shadow-emerald-100 aspect-[4/3] md:aspect-[3/2] flex flex-col justify-end`}
            >
              {/* Abstract shape */}
              <div
                className={`absolute top-6 right-6 w-20 h-20 md:w-28 md:h-28 rounded-full ${visual.icon} opacity-40 group-hover:opacity-60 transition-opacity duration-500`}
              />
              <div
                className={`absolute top-12 right-12 w-12 h-12 md:w-16 md:h-16 rounded-full ${visual.icon} opacity-20 group-hover:opacity-40 transition-opacity duration-700`}
              />

              <h2
                className={`font-display text-2xl md:text-3xl ${visual.accent} mb-1 relative z-10`}
              >
                {mood.label}
              </h2>
              <p
                className={`text-sm ${visual.accent} opacity-60 relative z-10`}
              >
                {mood.subtitle}
              </p>
            </motion.button>
          );
        })}
      </div>
    </div>
  );
}
