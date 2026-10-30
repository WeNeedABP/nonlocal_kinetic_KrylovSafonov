# Horizon-weighted action controls occupation even when endpoint action diverges

Date: 2026-10-30. Author: `/root/fixed_cutoff`.
Root proposed the horizon-weighted relative-entropy estimate and checked
the finite-prefix L2 calculation. Status: complete auxiliary corollaries;
independent audit requested.

Inputs read: GQA `cutoff_scalar_gram_quadratic_action.md`,
`ae9105d05414ada52e2324c29c989b9ae4b5a1a8`; SJO
`cutoff_small_shell_joint_occupation_response.md`,
`ca310024bb28c5d9029029d5f69f7c8c61813722`, independently audited in
`scalar_audit_small_shell_joint_occupation.md`,
`11376e508e3f2565d65ca4094c6ae21b1ffe6afe`.

Inheritance: BCS, `../2026-10-29-window/trace_bounded_copy_spectrum_uniform_occupation.md`,
already proves strong joint spatial L2 occupation for its bounded-copy
Fourier class, including applicable scalar-continued terminal cascades.
SAC already has phase occupation AC at strict preterminal times.
The statements below do not claim those conclusions as new. Their
additional scope is arbitrary predictable phase feedback, with explicit
weighted-action or prefix-growth hypotheses and no Fourier representation.

## CWA1. Weighted quadratic action and joint PHASE occupation entropy

Let P be a given actual even stable kinetic law on [0,T], with the same
zero-drift/no-continuous-martingale conventions as GQA. Fix a0>0 and
0<tau<T. Relative to the scalar reference with the same initial law,
define

    q_s=integral |k_s(w)-a0|^2/a0 nu(dw),
    w_(tau,T)(s)=T-max(tau,s),    0<=s<=T,
    W=E_P integral_0^T w_(tau,T)(s) q_s ds.               (CWA1.1)

Assume W<infinity. The FULL terminal unweighted action integral q_s ds
may be infinite. Let mu and mu0 be the probability measures obtained by
observing (t,X_t,V_t) at an independent uniform time in [tau,T] under
P and the scalar law. Then

    D_KL(mu || mu0)<=W/(T-tau).                          (CWA1.2)

The same bound holds for their projected joint (t,X_t) measures by
data processing. In particular both actual joint occupation measures
are absolutely continuous with respect to their scalar references and
to Lebesgue measure at positive times.

### Proof from actual stopped laws

For a law with deterministic finite quadratic action, the forward
likelihood of GQA has relative entropy up to time t

    E_P log Z_t
      =E_P integral_0^t integral
                    [k log(k/a0)-k+a0]nu(dw)ds
      <=E_P integral_0^t q_s ds.                         (CWA1.3)

The equality follows by the compensated logarithm formula under P;
the martingale term is integrable by the stable ratio bounds and the
quadratic action. The inequality uses, for r>0,

    r log r-r+1 <=(r-1)^2.

Projecting the path at time t cannot increase relative entropy. Since
the time marginal of both uniform-time observations is the same,
disintegration and Fubini give

    D_KL(mu || mu0)
       <=(T-tau)^(-1) integral_tau^T
                          E_P integral_0^t q_s ds dt
       =W/(T-tau).                                      (CWA1.4)

To remove the deterministic bound, stop the given actual law at its
first accumulated action m and continue with fresh scalar noise, as
in SQA. Every stopped law has action at most m, so (CWA1.4) applies.
Its weighted action is at most W: before the stop the path is the
original path, and afterward its action is zero.

For every t<T the hypothesis W<infinity implies finite action up to t
almost surely, because w_(tau,T)(s)>=T-t on [0,t]. Thus the action
stops increase to T or beyond. The normalized occupation measure of
the stopped law differs from the given law by total variation at most

    2 (T-tau)^(-1)
         E_P [T-max(tau,action_stop_m)]_+,

which tends to zero by bounded convergence. Relative-entropy lower
semicontinuity against the FIXED scalar reference proves (CWA1.2).
No full terminal path likelihood and no law uniqueness are assumed.

### Explicit uniform integrability consequence

The scalar phase density is bounded on [tau,T] by the positive-age
Fourier calculation SJO2. Consequently mu0(E)<=C_tau |E|/(T-tau)
for measurable phase-time sets. If D=W/(T-tau) and 0<mu0(E)<1, binary
data processing gives

    mu(E)<= [D+log 2]/log[1/mu0(E)].                     (CWA1.5)

Indeed binary relative entropy is at least
mu(E) log[1/mu0(E)]-log 2. Thus a uniform W bound gives a quantitative
Lebesgue uniform-integrability modulus for the JOINT phase occupation.
The same conclusion holds for joint spatial occupation. This is not a
claim about a deterministic terminal marginal.

## CWA2. Terminal burst cost

Suppose perturbation is confined to disjoint successive intervals I_j
with starting times a_j increasing to T. Assume a_j>=tau and the
quadratic action on I_j is at most A_j pathwise. Then

    W<=sum_j A_j(T-a_j).                                (CWA2.1)

Therefore the joint occupation entropy is bounded whenever this weighted
series converges, even if sum_j A_j diverges. For stable shell bursts of
radius delta_j, duration O(delta_j^sigma), and bounded amplitude, A_j
has a fixed uniform upper bound. If additionally T-a_j<=L delta_j^sigma
and sum_j delta_j^sigma<infinity, (CWA2.1) applies.

This allows pure or otherwise singular terminal marginals. It is a
quantitative occupation statement, and it does not change the scalar
reference on a sequence of time slices.

## CWA3. A stronger one-dimensional L2 telescope under a summability gate

There is a sharper norm conclusion if the prefix growth can be paid.
For definiteness use d=1 and an actual canonical terminal-burst
construction: P_j retains its first j bursts and is scalar afterward;
P_0 is scalar from the start. Each burst is a finite mark-band
perturbation with arbitrary predictable phase feedback, and the
prefixes agree on the common pre-burst paths. Suppose

    a_1>=tau>0,       T-a_j<=L delta_j^sigma,
    burst j is supported at |w|<=delta_j,
    its quadratic action is at most A_j.

Write B_(j-1)=sum_(i<j) A_i. Under one scalar reference, their likelihoods
Z_j and Z_(j-1) agree until a_j. The earlier-prefix likelihood is
constant after a_j. Conditional GQA on that retained past gives

    E_0 |Z_j-Z_(j-1)|^2
                    <=exp(B_(j-1))[exp(A_j)-1].          (CWA3.1)

Equivalently, the difference martingale has bracket supported in burst
j with this expected total mass. Apply SJO2--3 to that difference
martingale and the scalar future occupation test on [a_j,T]. The
scalar reference density, not an incoming actual density, pays the
phase integral. Consequently

    ||m_j-m_(j-1)||_(L2([tau,T] x R))
       <=C_tau exp(B_(j-1)/2)[exp(A_j)-1]^(1/2)
                                         delta_j^((1+sigma)/2).
                                                               (CWA3.2)

Thus the occupation densities converge in L2 if

    sum_j exp(B_(j-1)/2)[exp(A_j)-1]^(1/2)
                                      delta_j^((1+sigma)/2)<infinity.
                                                               (CWA3.3)

For example, A_j<=A_* and delta_j<=C q^j suffice when
exp(A_*/2) q^((1+sigma)/2)<1. No Fourier information about the
feedback is involved.

If the full actual cascade is defined by the same chronological
construction and agrees with prefix j before a_(j+1), its occupation
measure differs from the prefix measure by total variation at most
2(T-a_(j+1)). Hence the L2 limit in (CWA3.3) is its actual occupation.
This identification requires neither a global path likelihood nor a
terminal density. Literal existence at the accumulation point is a
separate actual-law requirement; for the usual bounded shell proposal
construction, sum_j delta_j<infinity pays the total proposal variation,
as in SAC. This note does not assert an unspecified Borel martingale
problem has a unique realization.

## CWA4. The unchanged obstruction

CWA1 does not remove the full quadratic action from the hypotheses: it
weights that action by the remaining observation horizon. A generic
stable-comparable row can differ from a0 on arbitrarily small marks at
every time, making q_s=infinity almost everywhere and W=infinity.
Field-weighted curvature estimates do not supply a finite W.

Likewise (CWA3.2) explicitly retains exp(B_(j-1)/2). Treating an arbitrary
non-scalar background as scalar without that cost would invalidate the
argument. The unrestricted target and its arbitrary small-mark spatial
communication interface remain unresolved.
