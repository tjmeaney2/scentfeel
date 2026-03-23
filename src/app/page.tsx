"use client";

import { useState, useCallback, useEffect } from "react";
import { AnimatePresence, motion } from "framer-motion";
import Image from "next/image";
import MoodStep from "@/components/MoodStep";
import OccasionStep from "@/components/OccasionStep";
import IntensityStep from "@/components/IntensityStep";
import ResultsStep from "@/components/ResultsStep";
import type { Step, Perfume, TreeDef } from "@/data/types";
import treeData from "@/data/tree.json";
import perfumeData from "@/data/perfumes.json";

const tree = treeData as TreeDef;
const perfumes = perfumeData as Perfume[];

const pageVariants = {
  initial: { opacity: 0, y: 20 },
  animate: { opacity: 1, y: 0 },
  exit: { opacity: 0, y: -20 },
};

export default function Home() {
  const [step, setStep] = useState<Step>("mood");
  const [selectedMood, setSelectedMood] = useState<string | null>(null);
  const [selectedOccasion, setSelectedOccasion] = useState<string | null>(null);
  const [selectedIntensity, setSelectedIntensity] = useState<string | null>(
    null
  );

  // Read URL params on mount
  useEffect(() => {
    const params = new URLSearchParams(window.location.search);
    const m = params.get("mood");
    const o = params.get("occasion");
    const i = params.get("intensity");
    if (m && tree.moods[m]) {
      setSelectedMood(m);
      if (o && tree.moods[m].occasions[o]) {
        setSelectedOccasion(o);
        if (i) {
          setSelectedIntensity(i);
          setStep("results");
        } else {
          setStep("intensity");
        }
      } else {
        setStep("occasion");
      }
    }
  }, []);

  // Update URL when selections change
  const updateUrl = useCallback(
    (mood: string | null, occasion: string | null, intensity: string | null) => {
      const params = new URLSearchParams();
      if (mood) params.set("mood", mood);
      if (occasion) params.set("occasion", occasion);
      if (intensity) params.set("intensity", intensity);
      const qs = params.toString();
      window.history.replaceState(
        {},
        "",
        qs ? `?${qs}` : window.location.pathname
      );
    },
    []
  );

  const handleMoodSelect = (moodId: string) => {
    setSelectedMood(moodId);
    setSelectedOccasion(null);
    setSelectedIntensity(null);
    setStep("occasion");
    updateUrl(moodId, null, null);
  };

  const handleOccasionSelect = (occasionId: string) => {
    setSelectedOccasion(occasionId);
    setSelectedIntensity(null);
    setStep("intensity");
    updateUrl(selectedMood, occasionId, null);
  };

  const handleIntensitySelect = (intensityId: string) => {
    setSelectedIntensity(intensityId);
    setStep("results");
    updateUrl(selectedMood, selectedOccasion, intensityId);

    // Save to localStorage
    const result = {
      mood: selectedMood,
      occasion: selectedOccasion,
      intensity: intensityId,
      timestamp: new Date().toISOString(),
    };
    try {
      const saved = JSON.parse(localStorage.getItem("scentfeel_history") || "[]");
      saved.unshift(result);
      localStorage.setItem(
        "scentfeel_history",
        JSON.stringify(saved.slice(0, 20))
      );
    } catch {
      // localStorage unavailable
    }
  };

  const handleRestart = () => {
    setStep("mood");
    setSelectedMood(null);
    setSelectedOccasion(null);
    setSelectedIntensity(null);
    updateUrl(null, null, null);
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  const handleShare = async () => {
    const url = window.location.href;
    try {
      await navigator.clipboard.writeText(url);
      alert("Link copied!");
    } catch {
      // Fallback
      prompt("Copy this link:", url);
    }
  };

  const handleBack = (toStep: Step) => {
    if (toStep === "mood") {
      setSelectedMood(null);
      setSelectedOccasion(null);
      setSelectedIntensity(null);
      updateUrl(null, null, null);
    } else if (toStep === "occasion") {
      setSelectedOccasion(null);
      setSelectedIntensity(null);
      updateUrl(selectedMood, null, null);
    }
    setStep(toStep);
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  // Filter results
  const getResults = (): Perfume[] => {
    if (!selectedMood || !selectedOccasion || !selectedIntensity) return [];
    return perfumes.filter(
      (p) =>
        p.moods.includes(selectedMood) &&
        p.occasions.includes(selectedOccasion) &&
        p.intensities.includes(selectedIntensity)
    );
  };

  const currentMood = selectedMood ? tree.moods[selectedMood] : null;

  return (
    <main className="relative">
      {/* Header with Kindly logo + emerald accent bar */}
      <div className="fixed top-0 left-0 right-0 z-50">
        <div className="h-1 bg-gradient-to-r from-emerald-600 to-emerald-500" />
        <motion.header
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ duration: 1, delay: 0.5 }}
          className="px-6 py-4 flex items-center justify-between bg-white/80 backdrop-blur-sm"
        >
          <button
            onClick={handleRestart}
            className="flex items-center gap-3 cursor-pointer hover:opacity-70 transition-opacity"
          >
            <Image
              src="/branding/Kindly Black.png"
              alt="Kindly Creative"
              width={100}
              height={30}
              className="h-6 w-auto"
            />
            <span className="text-gray-600 text-xs tracking-wide hidden sm:inline">
              /
            </span>
            <span className="font-display text-base tracking-wide hidden sm:inline">
              ScentFeel
            </span>
          </button>
          {step !== "mood" && (
            <button
              onClick={handleRestart}
              className="text-xs tracking-[0.15em] uppercase text-gray-600 hover:text-emerald-600 transition-colors cursor-pointer"
            >
              Start over
            </button>
          )}
        </motion.header>
      </div>

      {/* Steps */}
      <AnimatePresence mode="wait">
        {step === "mood" && (
          <motion.div
            key="mood"
            variants={pageVariants}
            initial="initial"
            animate="animate"
            exit="exit"
            transition={{ duration: 0.4 }}
          >
            <MoodStep moods={tree.moods} onSelect={handleMoodSelect} />
          </motion.div>
        )}

        {step === "occasion" && currentMood && selectedMood && (
          <motion.div
            key="occasion"
            variants={pageVariants}
            initial="initial"
            animate="animate"
            exit="exit"
            transition={{ duration: 0.4 }}
          >
            <OccasionStep
              mood={currentMood}
              moodId={selectedMood}
              onSelect={handleOccasionSelect}
              onBack={() => handleBack("mood")}
            />
          </motion.div>
        )}

        {step === "intensity" && currentMood && selectedOccasion && (
          <motion.div
            key="intensity"
            variants={pageVariants}
            initial="initial"
            animate="animate"
            exit="exit"
            transition={{ duration: 0.4 }}
          >
            <IntensityStep
              intensities={tree.intensities}
              moodLabel={currentMood.label}
              occasionLabel={
                currentMood.occasions[selectedOccasion]?.label || ""
              }
              onSelect={handleIntensitySelect}
              onBack={() => handleBack("occasion")}
            />
          </motion.div>
        )}

        {step === "results" &&
          selectedMood &&
          selectedOccasion &&
          selectedIntensity && (
            <motion.div
              key="results"
              variants={pageVariants}
              initial="initial"
              animate="animate"
              exit="exit"
              transition={{ duration: 0.4 }}
            >
              <ResultsStep
                results={getResults()}
                moodId={selectedMood}
                moodLabel={currentMood?.label || ""}
                occasionLabel={
                  currentMood?.occasions[selectedOccasion]?.label || ""
                }
                intensityLabel={
                  tree.intensities.find((i) => i.id === selectedIntensity)
                    ?.label || ""
                }
                onRestart={handleRestart}
                onShare={handleShare}
              />
            </motion.div>
          )}
      </AnimatePresence>

      {/* Kindly footer */}
      <footer className="border-t border-gray-100 py-8 px-6 text-center">
        <p className="text-xs text-gray-600 tracking-wide">
          A{" "}
          <a
            href="https://kindlycreativellc.com"
            target="_blank"
            rel="noopener noreferrer"
            className="text-emerald-600 hover:text-emerald-700 transition-colors"
          >
            Kindly Creative
          </a>{" "}
          project
        </p>
      </footer>
    </main>
  );
}
