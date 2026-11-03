# Audit of the ancient homogeneous Ornstein--Uhlenbeck degree floor

Date: 3 November 2026. Auditor: `/root/trace_geometry`.

Reviewed candidate: `copy_ancient_homogeneous_ornstein_uhlenbeck_gap.md`,
blob `55b09fc9941a71545449124c5e140a7fb097cc11`.

Verdict: **NO_GAP_FOUND** in the stated classical, one-active-position,
arbitrary-velocity-dimension theorem. I reconstructed AHO1--5 in full,
including the anisotropic barrier, exterior quotient comparison, literal
OU crossing process, fixed-set compensation, and actual stopped Dynkin
inequality. ST and planar PSH were read in full before this audit.

## 1. Reduction and anisotropic barrier

For tau=-t, differentiating

    U(-tau,x,v)=tau^(gamma/sigma)
          F(x/tau^((1+sigma)/sigma),v/tau^(1/sigma))

gives exactly `M^-F<=BF-(gamma/sigma)F<=M^+F`. The term z_1 in the
y drift has coefficient one and the reaction has the displayed negative
sign. Continuity on the compact ancient unit sphere supplies the stated
growth bound; signs at nonzero time-zero points persist at negative
times. No equation at the spacetime origin is required.

With k=1+sigma and q=y+z_1, the drift is diagonal:
`Bq=kq/sigma`, `Bz=z/sigma`. A physical velocity increment changes BOTH
q and z, as used in the candidate. Implicit differentiation of

    rho^2=1+|z|^2+q^2 rho^(-2sigma)

gives, with `A=q^2 rho^(-2sigma)` and `D=rho^2+sigma A`,

    rho_q=q rho^(1-2sigma)/D,
    rho_z=z rho/D,
    B rho^p=(p/sigma)rho^p(1-1/D).

The bound D>=rho^2 and the anisotropic rescaling at a point with
rho=rho_0 give the three separate second-derivative estimates in AHO5.
Combining the q and z derivatives along `(w_1,w)` then gives the
required `C|w|^2/rho` bound. Thus small centered increments of rho^p
are bounded by `C p rho^(p-2)|w|^2` uniformly for 0<p<=beta.

For the exterior marks only the positive increment is needed. The
global directional Lipschitz estimate gives the stated logarithmic
majorant after dividing by rho. Its radial integral is finite because
beta<sigma. This reconstructs `M^+rho^p<=C p rho^(p-sigma)`, including
the crucial factor p and with no false absolute bound on large negative
increments.

## 2. Exterior comparison despite the positive reaction

The drift remainder `p rho^p/(sigma D)` is absorbed by
`C p rho^(p-sigma)` because sigma<2 and rho>=1. Consequently the two
exterior supersolutions in AHO8 follow with one structural radius:
the subtraction of epsilon in rho^gamma-epsilon contributes the
strict negative constant `-gamma epsilon/sigma`, and beta>gamma gives
a separate negative leading term for rho^beta.

The candidate correctly avoids a maximum principle with an unjustified
positive zeroth-order coefficient. The positive barrier W dominates F
on the interior compact and at infinity. If F/W has a maximum greater
than one, `F-theta W` has a global zero maximum outside that compact.
Its transport derivatives agree at contact, its centered receiving
increments are ordered globally, and the reaction terms agree. Hence

    0<=M^+F-BF+(gamma/sigma)F
                         <=theta A_gamma W<0,

which is impossible. Passing delta to zero proves the upper comparison;
applying it to -F proves the lower one. The weighted normalization then
forces `M>=3/4`, while sign change forces `m<0` on the SAME compact.

Both the compact excess and the full receiving-tail excess follow
directly from these comparisons. In particular
`rho^gamma-1<=gamma rho^beta log rho` gives a uniform O(gamma) tail
cost at bounded comparison bases. No unproved angular compactness or
uniform modulus of a family is used.

## 3. Actual fixed-set crossing under the OU drift

For the literal comparison generator `L_k-B`, an impulse `M e_1` at
t_1 contributes

    -M[exp(-(t-t_1)/sigma)-exp(-k(t-t_1)/sigma)]

to the later scalar position. The coefficient is exact: the apparent
denominator `(k-1)/sigma` equals one. Two impulses with the indicated
opposite signs can therefore place the skeleton first below and then
above the entire fixed position interval, uniformly over the compact
initial box. A larger fixed box contains all such skeletons.

The event is imposed on the independent upper-intensity LARGE PROPOSALS
with state-independent guaranteed-acceptance marks. Conditioning on that
proposal configuration leaves the independent small driving measures
unchanged. Their even accepted compensated sum remains a martingale in
the conditional construction, and its bracket is bounded by
`C Lambda T_0 r^(2-sigma)`. The linear drift changes the noise-error
bound only by a fixed finite Gronwall factor. This is the same legitimate
finite-remainder mechanism as ST/PSH, with the extra linear drift fully
accounted for.

On the resulting event the scalar position crosses every position fiber
of the fixed phase set and has bounded speed. The scalar area formula
gives the exact lower occupation bound for its velocity-fiber volume.
Removing the post-hit segment costs at most `T_0 b_C P_A`. The lower
row on the bounded receiving marks gives the compensator estimate, with
the exit-causing receiving value included. Solving the two inequalities
gives AHO12. The set is fixed, and the hit time is variable; the proof
does not assert a terminal density or a moving-set minorization.

## 4. Cutoff, selected row, and true exit face

The exterior comparison bounds F by `[m-C gamma,M+C gamma]` on every
fixed enlarged cutoff support. Thus the displayed G is nonnegative
globally, including all possible post-exit receivers. On the comparison
box the cutoffs are one. Their only possible positive collision error
comes from the excess `(F-M-eta)_+` outside the velocity cutoff; the
full beta-growth logarithmic tail bounds it by C gamma.

For `G_0=M+eta-F`, the right inequality for F gives

    M^-G_0-BG_0=BF-M^+F<=(gamma/sigma)F.

This is the correct minimizing-row sign for Dynkin with `L_k-B`.
Classical local second differences permit replacement of that exact
minimizer by the lower row on |w|<=zeta, with an error tending to zero
for the fixed candidate. The receiving cutoff makes the global test
bounded and classical, so the literal process and actual stopped
Dynkin formula are legitimate.

At the chosen compact maximizer, G is only C_0 gamma. At a hit of the
half-volume lower set it is at least `(M-m)/2`, while at every other
exit it is nonnegative. The fixed-set hitting lower bound therefore
contradicts the Dynkin upper error for sufficiently small gamma. The
upper-half-volume case uses the lower extremal inequality and the
compact minimizer, with the same correct sign.

## 5. Scope retained

The result is a positive structural degree floor for the exact global
classical OU eigenprofile inclusion and its continuously parabolic-
homogeneous ancient interpretation. It allows physical-time dependence
and arbitrary velocity dimension with one active position coordinate.
The fixed-set mechanism is inherited from ST/PSH; the confining-profile
reduction and its globally controlled tail comparison are the new
pieces checked here.

No claim is made that a general sharp failure has a homogeneous tangent.
Continuous patched-viscosity profiles, discrete ancient homogeneity,
multiple active position coordinates, and the original unrestricted
kinetic Holder problem are outside the completed statement.
