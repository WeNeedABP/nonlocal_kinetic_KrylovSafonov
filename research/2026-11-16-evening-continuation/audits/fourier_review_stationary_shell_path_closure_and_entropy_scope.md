# Exact review of the single-shell-limit law and its entropy scope

Date: 2026-11-16 UTC. Reviewer: /root/fourier_contrast.
Abbreviation: SSC26, version 1.
Verdict: **NO_GAP_FOUND in the single circle-law closure and the strict
entropy-deficit compatibility stated below.** This is an internal
independent reconstruction, not formal verification. The reviewer did
not author the inherited GSF, GSL, IM, or RLO sources.

## 1. Exact source bindings and the question answered

The following complete sources were read directly.

- GSF: research/legacy-root/notes/2026-10-25c/geometric_shell_focus_integrability_20261025c.md,
  blob 1e212dc58dc9425eef19c04ab04c1bd068d9f6f1.
- GSL: research/legacy-root/notes/2026-10-25c/geometric_shell_singular_stationary_limit_20261025c.md,
  blob 80fb29fcfca86ca2ceba9cf56745ca29eee545c2.
- IM: research/legacy-root/notes/undated/invariant_measure_probe.md,
  blob f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676.
- RLO: research/2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md,
  blob 26b7c0f7d7e7a2b22dad4939a4993b34905bcac7.
- RLO audit: research/2026-11-03-evening/defect_audit_real_line_projected_occupation.md,
  blob 6f1cf3bb35acf7cdc4b44db7360d76c249148915.
- The full reconstruction research/2026-10-28/AUDIT.md,
  blob f86094a120c644f80c6bcbe84bd4f91f9aacf408, especially Section 6.
- LMS26 v1: ../notes/root_logarithmic_mean_sector_bound_and_sharp_entropy_deficit.md,
  blob ff8d8aeeb3a213ad867723ceca5bd76efe4135ec.

The question is whether the geometric-shell argument gives a SINGLE
fixed Borel full stable-comparable even row and an ACTUAL stationary
path law with a singular marginal component, or only finite smooth
approximants whose rough limit has not been identified. The answer is
the former, on the circle. GSL2--3 expressly supply the generator and
path-law closure. GSL does not assert a purely singular marginal or an
ordinary Euclidean kinetic spatial occupation counterexample.

## 2. Finite-shell facts and one fixed geometric ratio

Fix 0<sigma<2 and 0<lambda<Lambda. Let a0=(lambda+Lambda)/2 and
epsilon=(Lambda-lambda)/2. All jump integrals use real increments;
the state and tests are 2pi-periodic. For integer L>2,

    b_J(v,w)=a0+epsilon sum_{i=1}^J
                  1_{L^{-i}<=|w|<2L^{-i}} cos(L^i v).

Disjointness of the mark shells gives the original lambda,Lambda
bounds and evenness in w. The additive small-jump process below the
last shell, interlaced with finitely many proposals above it, is an
actual Feller process. A fixed positive Haar reset channel in the
large marks gives a unique invariant probability nu_J.

The Fourier stationary identity has a constant stable leading
multiplier and finitely many bounded shell multipliers. Starting with
Fourier coefficients bounded by one, successive use of that identity
gives arbitrarily high polynomial decay. Hence nu_J has a smooth
density. IM also verifies the trigonometric core, so the stationary
identities characterize invariance; no merely formal invariant
density is used.

For the one-shell generator M=a0 L0+epsilon cos(v)L1, its smooth
invariant pi has bias b0=pi(-cos)>0. This follows from the frequency-one
identity and the fact that a smooth probability cannot be supported on
the finite zero set of 1+cos(2v). The Haar reset gives exponential
mixing. Thus the centered Poisson corrector
chi=-integral_0^infinity P_t(-cos-b0)dt is bounded and solves
M chi=-cos-b0. Bounded perturbation of the stable multiplier then
bootstraps chi to every Sobolev order, hence C^infinity.

Testing stationarity with chi(L^i v), the matched shell and baseline
contribute exactly L^{i sigma}(-cos(L^i v)-b0). Coarser shells cost
C||chi||_infinity L^{j sigma}; finer shells cost
C||chi''||_infinity L^{2i+(sigma-2)j}. After division by L^{i sigma},
the two geometric tails are uniform in i,J. ONE sufficiently large
fixed integer L therefore gives

    nu_J[-cos(L^i v)] >= 3b0/4,  i<=J.                 (SSC1)

This is GSF2; no unproved microscopic independence is required.

## 3. A positive singular component in each weak subsequential limit

Put S_k=k^{-1} sum_{i=1}^k -cos(L^i v). Under Haar probability H,
these observables are reverse martingale differences: conditional on
L^{i+1}v modulo 2pi, the previous phase has L equally weighted inverse
branches and mean cosine zero. Conditional Hoeffding therefore gives

    H{S_k>b0/4} <= exp(-c0 k),  c0=b0^2/32.

For a weak limit nu_infinity of nu_J, each of the finitely many
continuous observables in S_k retains (SSC1). Since S_k<=1,

    nu_infinity{S_k>b0/2} >= b0/4 =: kappa0.

This is derived from the mean, rather than an invalid weak convergence
claim about open-set masses. Every tail union of these sets has mass
at least kappa0; continuity from above gives the same for their limsup.
The Haar estimates are summable, so this limsup is Haar-null.

The derivative bound ||S_k'||<=D_k=k^{-1} sum_{i=1}^k L^i gives
r_k=b0/(8D_k) comparable to k L^{-k}. Radius r_k neighborhoods of
{S_k>b0/2} lie in {S_k>b0/4}. A maximal r_k-separated cover has at
most C exp(-c0 k)/r_k centers. Its delta-Hausdorff covering cost,
summed over k, is finite for delta>1-c0/log L. Consequently there is
one Borel set E with

    H(E)=0,  dim_H E<=1-c0/log L<1,
    nu_infinity(E)>=kappa0>0.                         (SSC2)

This is a positive singular component. The statement that ALL of
nu_infinity is singular would require the separate superlacunary
moment argument used by the older audit/RLO, not GSF's mean bias alone.

## 4. The fixed limiting generator is identified

Define pointwise, for w!=0,

    b_infinity(v,w)=a0+epsilon sum_{i>=1}
                  1_{L^{-i}<=|w|<2L^{-i}} cos(L^i v).

At most one term is nonzero. Thus this is one Borel row with all the
required bounds and evenness. For a smooth periodic phi, centered
Taylor expansion gives

    ||(M_infinity-M_J)phi||_infinity
       <= C epsilon ||phi''||_infinity
                         sum_{i>J} L^{-(2-sigma)i} ->0.        (SSC3)

Each M_J phi is continuous. Its UNIFORM limit M_infinity phi is
therefore bounded and continuous, even though no uniform modulus for
the underlying row has been claimed. This is the central closure
mechanism. It gives nu_infinity(M_infinity phi)=0 by weak convergence
and (SSC3). Weak convergence is never applied directly to a generic
Borel coefficient-law product.

## 5. Actual stationary paths, not only a generator identity

Start each finite-shell process in nu_J. On the circle, compact
containment is automatic. The actual stable upper compensator and
evenness give, after every bounded stopping time tau,

    P(sup_{0<=u<=h} dist_T(Z^J_{tau+u},Z^J_tau)>eta | F_tau)
                       <= C h eta^{-sigma},  0<eta<1.         (SSC4)

To reconstruct this estimate, exclude increments above eta/2 by their
upper rate; the remaining compensated small-jump martingale has
bracket <=C h eta^{2-sigma}, so its L2 maximal inequality pays the
other term. All finite-annulus drift terms vanish by evenness. The
same argument on a real increment construction implies (SSC4)
before projection. No first moment of the large jumps is required.

Aldous tightness follows. The uniform modulus bound also excludes
fixed deterministic jumps in every limit law. Pass along a subsequence
with initial law nu_J converging to nu_infinity. For smooth phi,

    phi(Z_t^J)-phi(Z_0^J)-integral_0^t M_J phi(Z_s^J)ds

is a martingale uniformly bounded on every bounded time interval.
Replace M_J phi by the continuous bounded M_infinity phi using
(SSC3). In Skorokhod convergence, its time integral converges by
pointwise convergence at almost every time and bounded convergence;
the deterministic endpoint tests converge at the continuity times
just identified. Testing against bounded continuous past cylinder
functions and then applying a monotone class passes the martingale
identity. Thus the path limit is an actual martingale solution of
the SINGLE generator M_infinity.

Finite-J processes started invariant are stationary as path laws.
The same finite-dimensional passage preserves stationarity and the
one-time marginal nu_infinity. This proves the requested existence.
No uniqueness, prescribed common Markov selection, or general rough-row
existence theorem is imported. On the circle this identifies the
periodized generator; a real winding process is a separate matter.

## 6. Exact sharp-entropy compatibility for this very law

Let p_h be the strictly positive convolution heat kernel on the circle
for the unit reference stable generator L0, normalized relative to H.
Set rho_h=p_h*nu_infinity and

    theta=((Lambda-lambda)/(Lambda+lambda))^2 <1.

Then, for every h>0,

    Ent_H(rho_h) <= theta Ent_H(p_h).                 (SSC5)

This follows directly from the ORIGINAL-row sector inequality in
LMS26, with no weak differentiation of the singular measure.
At fixed h the observation kernels are smooth and strictly positive
on a compact group, so all logarithms and generator integrals are
legitimate. Convolving M_infinity^*nu_infinity=0, the complete physical
entropy current is zero. The common-latent sector inequality gives

    0 >= c [D_0(rho_h)-theta D_0(p_h)],
    c=(lambda+Lambda)/4.

Translation invariance identifies the full latent kernel production
with D_0(p_h); q depends on the latent source and mark but not on which
of the two observation outputs is used. Therefore

    D_0(rho_h)<=theta D_0(p_h).

The unit auxiliary heat flow satisfies
d_h Ent_H(rho_h)=-D_0(rho_h), and both rho_h and p_h tend uniformly to
1 as h tends to infinity. Integration from h to infinity proves
(SSC5). The same proof applies to any stationary circle law for the
full row, independently of the shell construction.

The stable kernel has Ent_H(p_h)=(1/sigma)log(1/h)+O(1) at small h.
Hence this ONE actual stationary singular-component law satisfies a
strict logarithmic entropy deficit. Nevertheless its relative entropy
at h=0 is infinite, and {rho_h:h>0 small} is not uniformly integrable:
if it were, the weak limiting measure nu_infinity would have a Haar
density, contradicting (SSC2).

Thus a strict LMS-type entropy deficit, even together with an actual
stationary full-row path law, cannot alone imply Lebesgue absolute
continuity or uniform integrability in the generic NONKINETIC scope.
The obstruction is actual, not merely a static posterior construction.

## 7. What the real-line and kinetic sources add, and what they do not

RLO uses the separate superlacunary construction in Section 6 of the
28 October audit, which has a PURELY singular invariant circle law.
Its finite-N paths are constructed on the REAL LINE before taking a
limit, retaining a flag for a finite real mark channel whose circle
projection is a Haar reset. Uniform real maximal estimates, compact
containment, and uniform continuous test-generator convergence pass
the JOINT real/flag martingale problem. This is the missing real lift
which the earlier 28 October audit expressly did not claim.

The first true marked reset, compensated with its real increment,
has Haar residue modulo the period. Shifting to that time and
recentering by its actual integer winding gives a compact uniform
REAL initial law. Optional sampling, not strong Markov uniqueness,
preserves the martingale identities. The pathwise null-occupation
carrier persists. Gluing two translated rows on their already proved
disjoint time-occupation carriers creates one Borel row supporting
two such laws; there is no weak passage through the glued row.

The independent RLO audit reconstructs all of these steps. The present
review checked the displayed passage and its dependencies but does
not relabel the RLO construction as new.

RLO5 then embeds the real law as Y_t=X_t+(T-t)V_t on a buffered
interval t<T, by dV=(T-t)^{-1}dY_{q(t)}, q'(t)=(T-t)^sigma.
The exact time/mark Jacobian produces one original stable-comparable
kinetic row. Its singular occupation is for the OUTGOING coordinate
Y_t. It is not a singularity theorem for actual X-time occupation.

Accordingly (SSC5) and RLO block a generic entropy-to-density shortcut
for a projected stable process. They do not block an argument that
uses the literal dX=Vdt chronology, the same native solution, and
actual spatial source/receiver information. They neither prove nor
refute the unrestricted kinetic Holder target.
