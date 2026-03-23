"use client";

import { motion } from "framer-motion";
import type { IntensityDef } from "@/data/types";

const INTENSITY_STYLES: Record<
  string,
  { bar: string; ring: string; size: string }
> = {
  whisper: {
    bar: "bg-emerald-200",
    ring: "ring-emerald-100",
    size: "w-8 h-8",
  },
  presence: {
    bar: "bg-emerald-400",
    ring: "ring-emerald-200",
    size: "w-14 h-14",
  },
  statement: {
    bar: "bg-emerald-600",
    ring: "ring-emerald-300",
    size: "w-20 h-20",
  },
};

interface IntensityStepProps {
  intensities: IntensityDef[];
  moodLabel: string;
  occasionLabel: string;
  onSelect: (intensityId: string) => void;
  onBack: () => void;
}

export default function IntensityStep({
  intensities,
  moodLabel,
  occasionLabel,
  onSelect,
  onBack,
}: IntensityStepProps) {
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
        Step 3 of 3
      </motion.p>

      <motion.h1
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8, delay: 0.1 }}
        className="font-display text-3xl md:text-5xl lg:text-6xl text-center mb-3 italic text-gray-900"
      >
        How loud?
      </motion.h1>

      <motion.p
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ duration: 0.6, delay: 0.3 }}
        className="text-gray-600 text-base md:text-lg mb-16 text-center max-w-md"
      >
        {moodLabel} &middot; {occasionLabel}
      </motion.p>

      <div className="flex flex-col gap-4 w-full max-w-lg">
        {intensities.map((intensity, i) => {
          const style =
            INTENSITY_STYLES[intensity.id] || INTENSITY_STYLES.presence;
          return (
            <motion.button
              key={intensity.id}
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ duration: 0.5, delay: 0.2 + i * 0.15 }}
              whileHover={{ scale: 1.01, x: 4 }}
              whileTap={{ scale: 0.99 }}
              onClick={() => onSelect(intensity.id)}
              className="group flex items-center gap-6 p-6 md:p-8 rounded-lg bg-gray-50 hover:bg-emerald-50 border border-gray-100 hover:border-emerald-200 transition-all duration-300 cursor-pointer text-left"
            >
              {/* Visual intensity indicator */}
              <div
                className={`${style.size} rounded-full ${style.bar} ring-2 ${style.ring} shrink-0 group-hover:scale-110 transition-transform duration-300`}
              />

              <div>
                <h2 className="font-display text-xl md:text-2xl text-gray-900 mb-0.5">
                  {intensity.label}
                </h2>
                <p className="text-gray-600 text-sm">{intensity.subtitle}</p>
              </div>
            </motion.button>
          );
        })}
      </div>
    </div>
  );
}
