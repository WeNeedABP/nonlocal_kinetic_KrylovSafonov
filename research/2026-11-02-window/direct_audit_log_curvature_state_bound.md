# Independent audit of the logarithmic-curvature state estimate

Date: 2026-11-02. Auditor: `/root/direct_contact`.
Frozen source: `current_log_curvature_state_entropy_bound.md`,
blob `1f3f7458150732c05368e5d3d7870135387a6fdc`.
Verdict: **NO_GAP_FOUND** in the stated signed-state scope. This does
not audit an unproved nonlinear time chain rule, source cancellation,
or a Gaussian heat-loss bound.

## 1. The two one-sided estimates

Write H=R^(-1)+|a|/S and r=n/m. Pairing each actual even row before
averaging over its own incoming history gives

    c_m >= -C Lambda H^sigma m.

For |w|H<=1, the paired observation-kernel increment is bounded below
by -C H^2 |w|^2 times the source kernel. For |w|H>1, positivity of
both receiving kernels gives the lower bound -2 times the source
kernel. The two radial integrals are respectively constant multiples
of H^sigma/(2-sigma) and H^sigma/sigma. No first tail moment is used.

The old entropy test is -G(r), where G=r Phi'-Phi lies in [0,Ar].
Multiplying the LOWER bound on c_m by this nonpositive test gives
exactly the required UPPER old contribution C A Lambda H^sigma N.
The sign is essential; there is no asserted pointwise upper bound
on c_m and no absolute bound on its entropy contribution.

For the recent test F=Phi'(r), rational ratio differentiation gives
|Dr|<=C H r and |D^2r|<=C H^2r in any normalized physical jump
direction. Therefore

    |D^2 F| <= C H^2 (|r^2 Phi'''|+|r Phi''|)
              <=C A H^2.

Also |Phi'(r1)-Phi'(r0)|<=A|log(r1/r0)|. Two-sided kernel moderation
bounds a physical jump of that logarithm by C log(1+H|w|). Small
paired marks and large marks thus give a bounded backward generator
of size C A Lambda H^sigma. Pullback through the common observation
preserves these bounds. Its integral against the actual recent
incoming weight costs N. The old and recent rows may differ.

## 2. Integrability and the scope of the claim

Each observed state density has finite L1 generator norm at fixed
observation scales, by the same paired-kernel estimate. An unbounded
old test can still have an infinite negative contribution. The
source's convention of pullback increments and a signed upper
quantity, rather than subtraction of two divergent pairings, retains
this possibility correctly.

For two nonzero finite priors, a compact set with positive mass gives
a polynomial lower bound on each rational convolution, while the
kernel maximum gives an upper bound. Their log ratio therefore grows
at most logarithmically at spatial infinity. Since Phi' has at most
logarithmic growth in its argument, its observation pullback is
finite. This checks the use of increments even for KL's unbounded
logarithm. Zero populations are treated by the trivial limiting case.

The note explicitly keeps all changes of actual weights outside the
state term. Neither future flag responses nor source/death terms are
silently absorbed into a common posterior generator. Its conditional
language about an evolution chain rule is necessary and sufficient.

## 3. The examples and the smaller-population factor

The listed derivatives for psi, KL and binary mixing reconstruct
exactly. For the latter,

    Phi''=1/[r(1+r)],
    r Phi'-Phi=log(1+r),
    r^2 Phi'''=-(1+2r)/(1+r)^2.

The perspective is unchanged by interchanging m and n. Applying the
same signed estimate in the two orders therefore gives the minimum
of their masses, with no extra logarithm. Mass normalization does not
change state production, although its source/death derivative must
be retained in an evolution. The source states this distinction.

The displayed shifted KL regularization has old-test magnitude
r-epsilon log(1+r/epsilon) in [0,r] and uniform curvature constants.
The analogous difference of shifted logarithms has the same uniform
bounds for binary mixing.

For the MCG affine-contraction remainder, subtract its value at zero.
Convexity then implies r Phi'-Phi>=0, and

    r Phi'(r)-Phi(r) = integral_0^r t Phi''(t) dt.

The explicit MCG curvature is bounded by C(1-rho)/[(1+r)(1+rho r)]
when rho is bounded below. Hence t Phi'' and t^2|Phi'''| are uniformly
C(1-rho), and the same small factor pays the old test by integration.
This verifies the final example without importing a sign for the
separate physical transport or heat terms.

The result is a genuine useful entropy-class extension of ASR/TCW,
not a new proof that those earlier psi bounds were absent. The
historical scope and the distinction from RHM/OBL are stated accurately.
