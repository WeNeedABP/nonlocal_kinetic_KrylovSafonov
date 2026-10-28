# Bounded velocity drift in the killed Fourier clock estimates

Date: 2026-10-28. Author: `/root/coupling`.
Status: auxiliary extension, independent audit requested.
Range: 1<=sigma<2. No assertion for sigma<1 is made here.

## BDF1. Exact modification of NMC/VCF

Retain NMC1's scalar interval or VCF1's velocity ball, nondegenerate
C2 transport F, consistent strong Markov family and even stable jump
bounds. Allow in addition a predictable velocity drift b_y with

    |b_y|<=B

before killing, and still no continuous martingale part. The drift may
be an arbitrary bounded Borel Markov function of clock time and current
velocity; no continuity or derivative bound on it is used. Then the
same killed high-frequency Fourier-TV estimate holds for 1<=sigma<2,
with constants allowed to depend also on B. In particular the killed
additive functional retains smooth densities at positive elapsed times.

## BDF2. Conditional maximal bound with its exact restriction

Write the velocity increment as its bounded drift integral plus the
zero-drift jump part. The large/small jump argument NDF2 therefore gives

    P(sup_(0<=r<=h)|V_(tau+r)-V_tau|>a |F_tau)
                    <=C Lambda h a^(-sigma),             (BDF2.1)

provided Bh<=a/2; changing the fixed constants covers any fixed fraction
of a. All estimates use the original law. Stopping after the exit jump
preserves the upper bound and the drift bound.

Under the natural Fourier rescaling time r^sigma and velocity r, the
drift becomes r^(sigma-1)b. For r<=1 and sigma>=1 it is bounded by B.
The even jump compensator introduces no annular drift correction under
this rescaling. This is the only new scale consideration.

## BDF3. Reset, tubes, boundary loss and cancellation

At normalized scale, choose the short reset duration in NDF3 small
enough for both its original upper-bound/no-selected-jump estimate and
the drift restriction B h <= r/8. For its radius rho this means choosing
kappa rho^sigma <=rho/(8B), in addition to the previous conditions;
rho is a fixed positive tube parameter, so this costs only a positive
structural constant. First-selected-jump compensation still gives the
same common receiver measure, with the original driftful killed Markov
continuation. No drift is removed or changed by that argument.

For NDF4's normalized tube construction, choose the finite block mesh
also to satisfy B h<=eta/32. Then every pre-jump and post-jump maximal
estimate used there remains valid by (BDF2.1). The number of blocks may
depend on B, but is finite and independent of the physical Fourier
scale r. Thus the positive tube mass is uniform at all r<=1.

PVC/VCF's boundary loss likewise uses h0=kappa0 r^sigma with kappa0
small enough that B h0<=r/8 for all r<=1. The same outward receiver
channel and two-case argument give a uniform positive killing mass.

All phase estimates concern retained paths and the smooth transport F;
they do not require the velocity drift to vanish. The common-marginal
trimming, approximate opposite phases, and killed Markov composition
are unchanged. The uniform block contraction therefore proves the
NMC/VCF Fourier decay for all sufficiently large frequencies, with the
same power sigma/(1+sigma) and constants depending on B. Low frequencies
remain bounded by one, which is sufficient for every spatial/clock
derivative after Fourier inversion.

## BDF4. Scope

This is a conditional extension for an actual consistent Markov family;
it does not assert existence or uniqueness for arbitrary Borel drifts.
The quadratic-phase application supplies the family by an explicit
deterministic change of variables and time change of the original
finite-interlacing law. Its clock drifts are smooth bounded functions
on the retained velocity region.

When sigma<1 the rescaled bound B r^(sigma-1) diverges. The present
fixed-center tube proof is then not uniform. Following a deterministic
drift flow may yield a separate auxiliary theorem for smooth drifts,
but neither that theorem nor the large-curvature compactness case is
proved here. BDF is used only in its stated sigma>=1 range.
