import React from 'react';

// Studio Syntropy design system 2.0.2: feedback names the fit to the case, never right or wrong.
// A tick for the answer that fits here (moss), a look-again arrow for one that doesn't (clay); always with words.
export const FITS = { zh: '適合這裡', en: 'Fits here' };
export const NOFIT = { zh: '不適合這裡', en: 'Doesn’t fit here' };
export const WHY = { zh: '為什麼', en: 'Why' };

export const FitsIcon: React.FC<{ className?: string }> = ({ className }) => (
  <svg aria-hidden="true" viewBox="0 0 20 20" width="20" height="20" className={className}>
    <path d="M4 10.5 L8.5 15 L16 5.5" fill="none" stroke="currentColor" strokeWidth={2.5} strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);

export const LookAgainIcon: React.FC<{ className?: string }> = ({ className }) => (
  <svg aria-hidden="true" viewBox="0 0 20 20" width="20" height="20" className={className}>
    <path d="M15 6.8 A6 6 0 1 0 16.1 11.6" fill="none" stroke="currentColor" strokeWidth={2.2} strokeLinecap="round" />
    <path d="M15.4 2.6 V6.9 H11.1" fill="none" stroke="currentColor" strokeWidth={2.2} strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);
