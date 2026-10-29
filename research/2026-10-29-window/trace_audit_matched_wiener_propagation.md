# Independent reconstruction of matched-shell Wiener propagation

Date: 2026-10-29. Reviewer: `/root/receiver_trace`.

**CANDIDATE_VERSION:**
`binary_matched_shell_wiener_holder_propagation.md`,
Git blob `0cfe7d7a73a10e9d64e348eb2592b9bf08074b0c` (MWP).

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate-agent written
reconstruction of MWP1--5, including every weighted-event and shell-shift
estimate and the actual spacetime step. Before reading the frozen proof,
this reviewer independently identified and communicated the matched-radius
idea and the expected small-kappa estimates. The author then supplied the
complete proof being audited. This is a mathematical reconstruction,
not a formal proof-assistant certificate or an independent rediscovery
claim about the underlying idea.

**SCOPE:** The new quantitative propagation estimate from the stated
matched coefficient geometry and actual CFU law. CFU's exact characteristic
identity and deterministic-time Markov property are imported at the frozen
version `316e2ecae8f709b4aeb392beafb5d2961febe594`, which this reviewer
authored and a separate agent audited. No independent certification of
this reviewer's own CFU source is claimed here.

**VERDICT: NO_GAP_FOUND.** The result propagates regularity measured by a
weighted finite Fourier measure. It supplies no estimate of that measure
norm by the terminal supremum norm, and hence no bounded-data smoothing
or unrestricted Holder conclusion.

## MWA1. The stopped free-event radius really has a uniform tail

Let p=1+sigma and R_0=|eta|+|xi|^(1/p)>0. Rescaling backward time by
R_0^(-sigma) gives a=eta/R_0 and b=xi/R_0^p, with
|a|+|b|^(1/p)=1. If the radius ratio exceeds z>2, the affine velocity
frequency a+yb must first reach absolute value at least z-1. Since
|b|<=1, integration up to that first threshold costs at least

    [ (z-1)^p-1 ]/p

in the normalized hazard integral. If the affine function first approaches
or crosses zero, that initial segment adds a nonnegative hazard cost; it
does not reverse the estimate. If b=0 the radius ratio remains one.

The event of crossing this threshold before the stopped first event
requires survival to that threshold. The same statement includes the
atom where the interval ends before any event. Thus MWP2.3 is valid
uniformly in the horizon and initial frequency. Integrating its tail in
the power identity gives E Y^kappa<=1+C kappa on every fixed compact
kappa range. Its event part AND terminal survival atom are both retained
in MWP2.2. This is the required constant tending to one, rather than
merely an unspecified finite weighted bound.

## MWA2. The shell comparison does not hide a shell-count loss

Subadditivity of the 1/p power gives

    R(theta plus or minus (n_j,m_j))<=R(theta)+C_* M_j.

On E_j, M_j<2/|w|. The nonnegative extra weight can therefore be
summed over disjoint shells and dominated by one integral over all marks.
Since R>=|eta|, the change of variables y=eta w yields exactly the
dimensionless B_kappa integral in MWP3.2. At eta=0 all shell symbols
vanish, so the apparent division is avoided rather than interpreted.

Near y=0 its differentiated integrand is bounded by
|y|^(1-sigma-kappa_0)log(2/|y|), integrable for kappa_0<2-sigma.
At infinity it has an extra inverse power. Dominated differentiation
therefore proves B_kappa=O(kappa), not merely pointwise convergence.
The upper bound is independent of radial gaps, shell number and phase
reset schedule. The geometry |n_j|<=C_n M_j^p and |m_j|<=C_m M_j is
used at precisely the shift-radius step and cannot be removed silently.

## MWA3. The weighted contraction and initial edge are correctly oriented

The CFU absolute shift operator has prefactor epsilon/2. After averaging
the two shifted radii, MWP3.4 contributes
epsilon(1+B_kappa)c_sigma |eta(u)|^sigma R(u)^kappa.
The stopped free-event density is
a_0 c_sigma |eta(u)|^sigma D(u)du. Their ratio is therefore exactly
q(1+B_kappa), q=epsilon/a_0. MWP2.2 bounds the remaining weighted event
integral by C_kappa R_0^kappa. Thus

    ||T||_W<=q(1+B_kappa)C_kappa<1

for a sufficiently small structural positive kappa. There is no factor
two missing in this calculation.

For two initial points, the plane-wave difference is at most
2[R(theta)d_k(z,z')]^kappa. When R d_k<=1, this follows from
|xi Delta x|+|eta Delta v|<=(R d_k)^p+R d_k; otherwise use the bound two.
The TERMINAL SURVIVAL part of MWP2.2 pays the free initial term. Applying
the weighted contraction separately to each term of the already justified
unweighted CFU series avoids assuming a weighted bound on its unknown
sum. The weight vanishes only at theta=0, where the characteristic
difference and all interactions vanish. MWP4.3 and its Fourier-measure
integration are therefore justified.

## MWA4. The time estimate survives sawtooth resets

For u(s,z)=P_(s,T)phi(z), deterministic-time conditioning gives

    u(s,z)-u(s+h,z)
      =E_(s,z)[u(s+h,Z_(s+h))-u(s+h,z)].

The spatial Holder seminorm at s+h is uniform by MWP4. The actual stable
increment estimate gives the velocity contribution h^(kappa/sigma).
For position, write

    Delta X=h v+integral_0^h (V_(s+r)-v)dr.

Raising to kappa/p, with kappa/p<1, yields the bounded-velocity ballistic
term h^(kappa/p) and the noise term

    h^(kappa/p) h^(kappa/(p sigma))=h^(kappa/sigma).

The requirement kappa<sigma pays all these moments. No derivative of the
time-dependent coefficient occurs, so a reset at s, s+h or in between
does not introduce an extra term. On bounded velocity regions the
Euclidean exponent kappa/(1+sigma) follows by the ordinary time/space
triangle decomposition. This is regularity propagation for the stated
terminal Fourier class, not smoothing from arbitrary bounded data.

## MWA5. Exact consequence for the active cascade

ODF and the more separated FPD construction satisfy the matched geometry,
so fixed smooth terminal data cannot create a no-positive-exponent
classical failure through these shell additions. A varying terminal
sequence with only an L_infinity bound can have an unbounded weighted
Wiener norm and is outside MWP. The proof also does not identify arbitrary
bounded classical profiles with data in that Fourier class. These
limitations are explicit in the reviewed note and are retained here.
