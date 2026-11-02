# Independent check of logarithmic age-mixture algebra

Date: 2026-11-02. Auditor: /root.
Source: stable_diagnostic_log_age_mixture_renormalization.md,
Git blob 6bf146cbd0249d3d7018cd6b0c618a1554cf81c8.
Verdict: NO GAP FOUND in the new algebra and conditional implications.
The inherited actual-source, Doob-compensator and TSE/RSE premises
are used with their existing audits, not reproved by this short check.

The mixture kernel integrates to1 and has the stated value at zero.
Its exact h to h^theta decomposition gives the LOWER entropy
direction in LAM3. It does not give the desired upper recursion.

For LAM4, perspective subadditivity with old populations
(1-epsilon)m and epsilon m gives the upper bound. The old-denominator
change costs at most N log(1/(1-epsilon)); the second population costs
B log(1+K/epsilon). Both additions in LAM6 have mass O(1/log1/h)
and cap O(1/(ell log1/h)). Epsilon=1/log1/h makes their value cost
bounded even though the cap diverges. Adding the bounded actual
future remainder and the O(ell) old correction gives LAM7 at the
SAME observation. This is an entropy-value comparison only.

Linearity of the original exponential population equations gives
the exact receiving coefficient (1/h-1)/log1/h and death integral
int n_a da/a^2 /log1/h. Pairing that death with the mixed score
log(1+r) is mandatory.

For the pointwise nonlinear death bound, u=1/a and b=a r_a give
Hr=int b du and Hd=int u b du with 0<=b<=1. If z=Hr, the minimum
moment at fixed mass z is z+z^2/2: moving mass to [1,1+z] lowers
the moment, as proved by the signed product in LAM6. Thus
d>=r+(H/2)r^2, with exactly the displayed constant. No monotonicity
of entropy in age has been assumed.

Under the stated inherited transverse-source escape estimate, its
logarithmic average is O(1/H). The approximate identity still has
the same receiving-source narrow limit. Uniform entropy would give
weak-L1 compactness relative to the fixed whole observed measure;
the weak-L1 and narrow limits then contradict their different mass
on the same Borel carrier. This conditional divergence argument is
valid and supplies no quantitative spatial-blur/age diagonal.

None of these statements pays the actual signed spatial current,
the upper entropy recursion or the diverging receiving-source scale.

