# Independent audit of the periodic unit-amplitude phase obstruction

## CANDIDATE_VERSION

Complete PPH1–PPH4 and the concluding local unit-amplitude extension in
`periodic_phase_probe.md`, frozen Git blob
`aeed19e8efaeb3445ccdcc64b98c80f7ffe52247`.

The workspace identity was verified before and during review. No
mathematical source was edited.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

The principal reviewer is a separate spawned LLM worker, not the author
of this candidate. It reloaded SUMMARY and the exact target, read the
complete frozen file, and reconstructed every PPH step, including the
return event, stopping time and both frequency regimes. It also read
the exact extremal realization and OU support dependencies used below.
Prior related audits and project messages were visible; a blinded or
fresh-context review is not claimed.

A child reviewer read the complete candidate for context and separately
reconstructed PPH2–PPH3 and the local unit-amplitude extension, reporting
NO_GAP_FOUND there. It explicitly did not replace the principal review
of the controlled-return construction and final phase mismatch. The
child inherited task context. These are written LLM checks, not formal
verification or external expert certification.

## SCOPE_CHECKED_AND_NOT_CHECKED

The conclusion is checked in one spatial and one velocity dimension,
for each fixed 0<sigma<2 and 0<lambda<=Lambda. The phase phi is real,
globally classical with the stated local C1(X)/C2(V) regularity and
compact-continuous derivatives. No uniform derivative bound is used.
For `U=cos(omega q+phi)` satisfying the global extremal defect sandwich,
the proof gives `e>=c omega` for omega>=1 and `e>=c omega^2` for
0<omega<=1. It also checks the constant-amplitude scaling and the
essential almost-everywhere formulation.

The local extension retains the classical regularity and global
`|F|<=1`, and assumes unit modulus on a neighborhood of the closure of
the specific origin-centered intrinsic rectangle used for the return
argument, at T=min(1,1/omega). Only this plateau version is checked; an
arbitrary variable-amplitude harmonic profile need not satisfy it.

No result for several unrelated harmonics, a general variable-amplitude
periodic class, higher-dimensional exact spatial return, or the full
kinetic Holder target is certified. No counterexample is constructed.

## VERDICT

**NO_GAP_FOUND** in the complete frozen PPH1–PPH4 and its stated local
unit-amplitude extension.

## ISSUES

No material mathematical gap located. The maximum-phase and quadrature
choices are made separately at each base after pointwise extension of
the inequalities. They do not require one kernel to realize the
profile equation at all phases. The autonomous kernel is selected only
for the quadrature identity, while the energy estimate already holds
for every admissible kernel.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. Maximum phase yields a pointwise bound for every kernel

At a fixed base z select q so omega q+phi(z) is zero modulo 2pi.
Then U(z)=1, every first derivative of U vanishes, and all receiving
values are at most one. Consequently

    M^+ U(z) = -lambda E_0(z),
    E_0(z) = integral [1-cos(phi(X,V+w)-phi(X,V))]nu(dw).

The upper inequality `0<=M^+U+e` gives E_0<=e/lambda. Near zero the
integrand is O(w^2) by local smoothness; its bounded tail is integrable.
Thus the displayed identity and estimate are legitimate, not merely
formal principal-value manipulations.

For F=exp(i phi), `|F(V+w)-F(V)|^2=2(1-cos Delta phi)`, so
`Gamma_k(F)<=2Lambda e/lambda` for every admissible kernel. This is a
uniform pointwise bound at each base, even though the q chosen to
obtain it changes with the base.

For two velocities separated by h>0, the interval of length h centered
at their midpoint is exactly the interval between them. Distances to
either endpoint are at most h. Each endpoint's weighted energy bound
therefore bounds its unweighted squared-difference integral on that
interval by `C e h^(1+sigma)`. Squaring the triangle inequality,
integrating and dividing by h gives PPH2.3. No derivative bound or
integrated-in-base energy is substituted for the pointwise premise.

### 2. Quadrature gives an admissible autonomous complex evolution

At the quadrature choice omega q+phi(z)=pi/2, the transport is
`-(omega+Bphi)` and the collision value is -I_k. If I_min and I_max
are the minimum and maximum possible I_k, the sandwich becomes

    I_min-e <= omega+Bphi <= I_max+e.

The centered sine difference is even in w and absolutely integrable
against nu: local second derivatives handle small w and bounded sine
handles the tail. Choosing lambda or Lambda according to its sign
therefore attains both endpoint integrals. Projection of omega+Bphi
onto this interval and scalar interpolation of those two kernels are
measurable in z. The result is one even autonomous admissible kernel;
when the interval collapses either endpoint is valid.

For this kernel,

    L_k F = F(-E_k+iI_k),
    -BF = -iF Bphi,

and hence

    A F = i omega F + F[-E_k+i(I_k-omega-Bphi)].

The real dissipative term -E_k is retained, and
`E_k<=Lambda E_0<=Lambda e/lambda`. Both components of the residual
are therefore bounded by a structural multiple of e.

### 3. The cutoff changes the source but preserves the energy bound

Choose a compact domain containing the comparison rectangle and a
velocity margin. Extending the selected kernel by lambda outside it
does not change its collision action at interior bases. Replacing the
coefficient by lambda on |w|<=zeta changes L F on those bases by at
most `C||D_V^2F||_(local) zeta^(2-sigma)`. For each fixed classical F
and e>0, choose zeta so this is at most e. It may be decreased further
to meet the rescaled support requirement without changing any
structural estimate.

The modified kernel remains fully elliptic and increment even. The
bound on Gamma holds for every such kernel, so it needs no additional
cutoff error. The resulting actual process is additive lambda-stable
OU noise plus accepted finite residual proposals, with no rough-limit
existence premise.

For the stopped process, multiplication by exp(-i omega t) makes the
drift exactly the rotated residual, of magnitude at most Ce. Jump
squares are unchanged by this unit-modulus deterministic factor. The
compensated complex martingale therefore has expected quadratic
variation at most CeT. Its L2 isometry, followed by
`|M+D|^2<=2|M|^2+2|D|^2`, gives

    E|exp(-i omega tau)F(Z_tau)-F(Z_0)|^2
        <= C(eT+e^2T^2).

Only pre-exit generator bounds are used. Jumps overshooting the compact
domain retain bounded terminal F values, so their contribution is not
discarded. Localizing first, if necessary, justifies the formula from
the stated compact classical regularity. No derivative factor omega
survives in the residual: its deterministic rotation cancels exactly.

### 4. The return event is uniform on intrinsic time scales

At physical duration T<=1, rescale velocity by T^(1/sigma), position
by T^(1+1/sigma) and time by T. The normalized drift is
`(-aT Xhat-Vhat,-bT Vhat)`, and stable scaling preserves lambda,Lambda.
The response of position to a velocity mark with remaining time u is

    g_T(u)=[exp(-aTu)-exp(-bTu)]/T
           =-integral_0^u exp(-aT(u-r))exp(-bTr)dr.

The second expression verifies continuity at T=0 with value -u, and
strict uniform negativity on each positive time window for T in [0,1].
A positive mark near time 1/8 consequently gives a fixed negative
position margin at time 3/8. A sufficiently larger negative mark near
1/2 gives a fixed positive margin at time 3/4, uniformly in T. Small
fixed mark and time windows preserve both inequalities; all skeletons
stay in one fixed rescaled rectangle.

The two guaranteed accepted large proposals, with no others above a
small threshold, have positive probability independent of T and of
sufficiently small physical zeta. Condition on their complete proposal
configuration. The independent small drivers retain predictable
state-dependent acceptance; evenness makes their compensated sum a
martingale with conditional maximal second moment
`C Lambda r^(2-sigma)`. The linear OU convolution is bounded by a
uniform multiple of that maximum because aT and bT stay bounded.
Choose r so the conditional margin failure probability is at most
one half, then multiply by the large-event probability. This provides
p_0>0 without subtracting an unconditional error from a rare event.

Position is continuous, so the first hit of zero at or after 3T/8,
capped by exit and T, is a stopping time. On the constructed event it
is attained before 3T/4 and before exit. It satisfies exactly X_tau=0,
not merely closeness to zero. Also `|V_tau|<=R T^(1/sigma)`, so the
velocity modulus from PPH2 yields
`|F(Z_tau)-F(0,0)|^2<=CeT` there. This exact return is the step
specific to one spatial dimension; it avoids using any uncontrolled
spatial phase modulus.

### 5. The two frequency regimes and zero defect are handled separately

For omega>=1 take T=1/omega. On the return event,
`omega tau in [3/8,3/4]`, so the unit-complex rotation differs from one
by a fixed positive amount. Since |F(0,0)|=1,

    |exp(-i omega tau)-1|
       <= |F(Z_tau)-F(0,0)|
          +|exp(-i omega tau)F(Z_tau)-F(0,0)|.

Square and average on the return event. Its fixed probability, the
return velocity modulus and the stopped martingale estimate give
`p_0 c_1^2<=C(eT+e^2T^2)`. Thus eT is bounded below structurally,
which is precisely e>=c omega. This inference does not assume e<=1.

For 0<omega<=1 take T=1. The return window gives a lower bound
`|exp(-i omega tau)-1|>=c_1 omega` uniformly down to omega=0,
using the elementary sine bound on angles in [0,3/4]. The same argument
gives `p_0 c_1^2 omega^2<=C(e+e^2)`. If e<=1 this implies the stated
quadratic bound; if e>1, decrease c and use omega<=1. There is no
division by omega hidden in this small-frequency case.

For e=0, apply the argument with any positive epsilon in its place and
choose the corresponding actual cutoff. The constants do not depend
on that cutoff or epsilon, yielding a contradiction as epsilon tends
to zero for fixed positive omega. A zero truncation error is not
assumed. Positive constant amplitude A follows by dividing the entire
extremal sandwich by A and using positive homogeneity.

### 6. Essential inequalities and the local plateau extension

For the global classical profile, the two extremal expressions and
transport are continuous in all base variables. Uniform local Hessian
control treats small increments, dominated convergence treats finite
annuli, and global boundedness treats tails. Thus an essential
almost-everywhere sandwich extends pointwise before the base-dependent
phase choices. No exceptional-base evaluation of an essential defect
is being made in the realization step.

For the local extension, unit modulus at a comparison base implies
that after phase alignment it is a global receiving maximum, since
|F|<=1 everywhere. The identity

    2[1-Re(F(V+w)conj(F(V)))]
       =|F(V+w)-F(V)|^2+1-|F(V+w)|^2

therefore controls the jump-square energy even for receiving velocities
outside the plateau. Only comparison-base energy is used in the
stopped martingale argument. Both endpoints of the return modulus are
in the unit plateau, so its averaging proof still applies.

On this open unit-modulus region local phases exist with the inherited
classical regularity; `Bphi=Im(conj(F)BF)` and the centered imaginary
collision integral make the quadrature selection independent of phase
branch choices. A global real lift of F is unnecessary. The
neighborhood of the rectangle closure covers boundary and local
Hessian requirements. None of these facts supplies the maximum-phase
energy bound where the amplitude varies at the comparison base, so the
explicit exclusion of the general variable-amplitude class remains
substantive.

## SOURCE_AND_HYPOTHESIS_CHECKS

The following workspace identities were verified. Only the listed
load-bearing scopes are used.

| Source | Blob | Used scope |
| --- | --- | --- |
| `extremal_reduction.md` | `7e2fd2691c69902a83d580e20c1d26a18b3b8de1` | ER1 pointwise endpoint-kernel interpolation, reconstructed for centered sine |
| `stationary_crossing_gap.md` | `fc8c32f0e09710a61a838c2486fe350408dd276f` | SCG3 actual full-lower-bound two-jump crossing and conditional small-noise method; no measurable-set crossing theorem is needed |
| `temporal_profile_probe.md` | `b3f822bbc2b38a37beda157ed6cca444e0ae7c24` | TP3 OU response and conditional support construction, reconstructed directly in PPH4 |

The full proof uses actual finite-remainder processes and a cutoff
chosen for each fixed test, with all estimates independent of that
choice. No exact-target Holder estimate, general periodic-profile gap,
rough-process limit or unsupported kernel symmetry is a premise.
