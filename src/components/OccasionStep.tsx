"use client";

import { motion } from "framer-motion";
import type { MoodDef } from "@/data/types";

const OCCASION_IMAGES: Record<string, string> = {
  "rainy-sunday": "bg-gradient-to-br from-gray-200 to-stone-300",
  "date-night": "bg-gradient-to-br from-rose-100 to-pink-200",
  "daily-comfort": "bg-gradient-to-br from-amber-50 to-yellow-100",
  "travel-memory": "bg-gradient-to-br from-sky-100 to-blue-200",
  "night-out": "bg-gradient-to-br from-gray-800 to-gray-900",
  "main-character-energy": "bg-gradient-to-br from-amber-200 to-orange-300",
  "quiet-power": "bg-gradient-to-br from-gray-100 to-gray-200",
  "forest-witch": "bg-gradient-to-br from-emerald-700 to-emerald-900",
};

const OCCASION_TEXT_COLOR: Record<string, string> = {
  "night-out": "text-white",
  "forest-witch": "text-white",
};

interface OccasionStepProps {
  mood: MoodDef;
  moodId: string;
  onSelect: (occasionId: string) => void;
  onBack: () => void;
}

export default function OccasionStep({
  mood,
  onSelect,
  onBack,
}: OccasionStepProps) {
  const entries = Object.entries(mood.occasions);

  return (
    <div className="min-h-[100dvh] flex flex-col items-center justify-center px-4 py-24">
      <motion.button
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ duration: 0.4 }}
        onClick={onBack}
        className="text-gray-600 text-sm tracking-wide mb-6 hover:text-emerald-600 transition-colors cursor-pointer"
      >
        &larr; back
      </motion.button>

      <motion.p
        initial={{ opacity: 0, y: 10 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
        className="text-emerald-600 text-xs tracking-[0.25em] uppercase font-medium mb-6"
      >
        Step 2 of 3
      </motion.p>

      <motion.h1
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8, delay: 0.1 }}
        className="font-display text-3xl md:text-5xl lg:text-6xl text-center mb-3 italic text-gray-900"
      >
        {mood.label}
      </motion.h1>

      <motion.p
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ duration: 0.6, delay: 0.3 }}
        className="text-gray-600 text-base md:text-lg mb-16 text-center"
      >
        When would you wear this feeling?
      </motion.p>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 md:gap-6 w-full max-w-3xl">
        {entries.map(([id, occasion], i) => {
          const bg =
            OCCASION_IMAGES[id] ||
            "bg-gradient-to-br from-gray-100 to-gray-200";
          const textColor = OCCASION_TEXT_COLOR[id] || "text-gray-900";
          return (
            <motion.button
              key={id}
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.2 + i * 0.1 }}
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
              onClick={() => onSelect(id)}
              className={`group relative overflow-hidden rounded-lg ${bg} p-8 md:p-10 text-left cursor-pointer transition-shadow duration-300 hover:shadow-lg hover:shadow-emerald-100 aspect-[3/2] flex flex-col justify-end`}
            >
              <h2
                className={`font-display text-2xl md:text-3xl ${textColor} mb-1`}
              >
                {occasion.label}
              </h2>
              <p className={`text-sm ${textColor} opacity-60`}>
                {occasion.subtitle}
              </p>
            </motion.button>
          );
        })}
      </div>
    </div>
  );
}
