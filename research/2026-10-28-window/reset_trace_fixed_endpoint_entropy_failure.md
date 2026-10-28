# Actual failure of fixed-endpoint projected-likelihood uniform integrability

Date: 2026-10-28. Author: `/root/reset_trace`.
Status: proved auxiliary corollary of KES, FGR, and FSD. Independent audit
requested. This is a fixed-terminal-time statement. It neither disproves the
independent-time-averaged reset criterion nor supplies a Holder counterexample.

Inputs inspected in full: KES1--6 in
`entropy_approximation_kinetic_endpoint_segregation.md` (blob
e614956199e10b0b369a82ebf634dc58bb693217), its inherited nonkinetic source section,
FGR in `finite_gaussian_reset_equivalence_20261027a.md`, FSD in
`fast_reset_free_semigroup_duhamel_20261027a.md`, and PET in
`reset_trace_projected_entropy_criterion.md`. The new KES lift has a separate
independent audit; its inherited nonkinetic theorem remains an explicit input.

## KFE1. One actual law, endpoint tag, and the same reset family

Fix 0<sigma<2, strict ellipticity contrast lambda<Lambda, and T>0. Take the two
KES laws with their common smooth compactly supported product initial density
and common Borel kinetic coefficient. First choose a fair initial tag I, then
run its corresponding law. Denote the resulting actual mixture law by P. Since
the initial phase density is the same in the two branches, I is independent of
(X_0,V_0). The kernel is one common increment-even stable-comparable coefficient,
not a tag-dependent choice of coefficient. The two disjoint periodic null
endpoint carriers supply a Borel chi:R->{0,1} such that

    I=chi(X_T), P-almost surely.

For every finite q>=1 apply FGR's likelihood to P, adding genuine receiving
resets of rate q with distribution N(0,q). Write the resulting equivalent law
as Q_q. The construction in FGR2--4 does not require a label identity over a
time interval: that identity is used there only to preserve it. Hence the same
likelihood is valid here and preserves the displayed endpoint identity and the
joint initial tagged law. Original stable characteristics, conservativity, and
literal kinetic transport remain exactly those required by FSD. KES supplies
compact initial phase data, in particular every positive initial velocity
moment; FSD's comparison itself needs no such moment.

Define

    mu=Law_P(X_T),   mu_q=Law_(Q_q)(X_T),
    w_q=dmu_q/dmu,   H_q=D(mu_q||mu).

For independent standard Gaussian G let

    R_P(r)=E_P Var(I | X_T+rG),
    R_q(r)=E_(Q_q) Var(I | X_T+rG).

The same chi is exact for all finite q. Equivalence gives mu_q equivalent to mu
and the same derivative w_q also governs the tagged endpoint measure.

## KFE2. Exact free-reference risk and paid actual risk floor

The free reset law starts with I independent of the entire initial phase and
uses reset randomness independent of I. Therefore its tag is independent of
its position at EVERY time and after EVERY independent Gaussian observation.
Its squared Bayes risk is exactly 1/4, without taking a random-flight limit.

FSD1.1--1.2 applies at the deterministic time T. The risk integrand ab/(a+b)
is 1-Lipschitz in (a,b) for the sum norm on nonnegative pairs. Consequently

    R_q(r) >= 1/4-C_T[q^(-sigma)+q^(-1-sigma)r^(-sigma)].

Choose one finite L so that C_T L^(-sigma)<=1/16. At

    r_q=L q^(-1-1/sigma)

and all sufficiently large q, r_q<=1 and C_T q^(-sigma)<=1/16, giving

    R_q(r_q)>=rho,       rho=1/8.                         (KFE2.1)

Every no-future-reset branch is already included in FSD's displayed bound.
No time averaging, endpoint density of X_T, or reference/actual independence
has been inserted into this comparison.

On the other hand, exact endpoint visibility under P implies

    delta_q:=R_P(r_q)->0.                                 (KFE2.2)

To see this without any rate assumption, approximate chi in L2(mu) by bounded
continuous functions in [0,1]. For each fixed such function f, bounded
convergence gives f(X_T+rG)->f(X_T) in L2 as r decreases to zero. Posterior
optimality and then approximation give (KFE2.2). No logarithmic LSP rate is
claimed for this KES law.

## KFE3. Diverging endpoint entropy and unavoidable concentration

Let eta_q(y)=E_P[I | X_T+r_qG=y], and define

    e_q(x)=E_G |chi(x)-eta_q(x+r_qG)|^2,     0<=e_q<=1.

Then int e_q dmu=delta_q, while posterior optimality under Q_q and KFE2.1 give

    int w_q e_q dmu >=rho.

The PET2 binary-randomization argument therefore proves

    H_q >=rho log(1/delta_q)-log 2 -> infinity.           (KFE3.1)

If delta_q were zero, absolute continuity would contradict the preceding
positive lower bound; thus the displayed logarithm is legitimate at these
scales. The divergence has no asserted quantitative rate.

More strongly, set A_q=rho/(2delta_q). Splitting the integral at w_q=A_q gives

    int_(w_q>A_q) w_q dmu >=rho/2,
    mu{w_q>A_q} <=1/A_q=2delta_q/rho ->0.                (KFE3.2)

Hence the endpoint likelihood densities are not uniformly integrable along
ANY sequence q_n->infinity. For every p>1, Holder's inequality also gives

    ||w_q||_Lp(mu) >=rho delta_q^(-(1-1/p)) -> infinity. (KFE3.3)

These are actual-law statements for one fixed base law and the genuine FGR
family, not rounded endpoint or frozen-prior diagnostics.

## KFE4. Precisely what this rules out

A uniform fixed-time endpoint projected-entropy or likelihood-UI assertion for
all actual even stable kinetic laws is false, even with common smooth compact
initial phase densities and literal conservative kinetic transport. Thus a
proof of the reset route must retain the independent observed time U and/or
specific information from the MRP/LSP failure law.

KES proves spatial segregation at one prescribed terminal time. It does not
prove that this time is isolated, nor does it establish segregation on a set
of times of positive Lebesgue measure. Accordingly none of KFE3's divergence
statements is transferred to the independent-time-averaged projected measures
Law(U,X_U). The time-averaged PET/FRTC criterion remains open.
