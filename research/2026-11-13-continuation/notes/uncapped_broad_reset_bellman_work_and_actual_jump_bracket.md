# Uncapped broad resets retain the Bellman work and actual jump bracket

Date: 2026-11-13. Author: /root/smooth_baseline.
Version: UBR v1, frozen candidate. Independent audit requested.
Scope: a quantitative full-law consequence of BPF for the established
broad-reset experiment. No spatial occupation or Holder theorem is claimed.

## UBR1. Inputs, provenance, and distinction from earlier acceleration

Read in full:

- BPF v1, notes/bounded_bellman_potentials_and_finite_channel_law_transfer.md,
  blob 8e762cf83639c06a399b61a1e9e24fbe2ea8870d;
  root audit 229b7839342fb999dec1801cc9a063be715a6069.
- FCD, research/2026-11-10-transport/notes/
  fixed_clock_dilated_source_and_fast_weight_diffusion.md,
  blob f6bc228d23bce4e0fa99d8f04cefd983bed4ee21;
  root audit 54db9418f005626bd46e9f07f3b27fa17269260d.
- CAC, research/2026-11-10-transport/notes/
  capped_broad_source_acceleration_preserves_full_native_curvature.md,
  blob f851e6d090107fb650ffa65b4e550c12bd28c709.
- HST, research/2026-11-10-transport/notes/
  high_rate_seeded_reset_total_variation_and_uniform_source_refit.md,
  blob 4f6bd2a92baa18b9baa033985f7d40865440438a.

FCD already constructs the uncapped broad-reset family and its Brownian
weak limit on the original physical clock. Its old bounded-observable
likelihood estimate did not transfer an arbitrary unbounded curvature
functional from a first moment alone. CAC solved that issue for the old
native ledger by capping the reset count. BPF supplies a different input
for the new Bellman V: all moments of its integrated work, uniformly in
the Bellman mark cutoffs and without phase derivatives. The conclusion
here is that the UNCAPPED FCD law retains that V work. The old W ledger
does not acquire these moments by assertion.

Fix one GSM baseline P and its global finite-cutoff Bellman V, J, g,
A(t), I, and native error D as in BPF. Set d0=D+epsilon.
Write all formulas first for this classical V; limiting claims are
specified separately in UBR7. Assume the initial law is the tagged
product spatial law times one common velocity probability r0, as in FCD1.
The tagged spatial factors need not coincide. All source and overshoot
receivers are the actual full receivers.

## UBR2. Optional jump-square moments

In addition to BPF's three integrated densities, define the optional
jump-square functional on the full path

    Q_V = sum_(0<t<=H) |V(t,Z_t)-V(t,Z_(t-))|^2.                        (UBR1)

It is a sum over the actual phase jumps. Every summand is in [0,1].
Under the baseline, compensation and BPF10 give, from every starting
state/time,

    E_(s,z) Q_V[s,H] <= 2,              E_P Q_V <= C d0.                (UBR2)

These bounds imply, for every p>=2,

    E_P Q_V^p <= (C p)^p E_P Q_V.                                     (UBR3)

Here is a proof that does not replace an optional bracket by its
compensator inside a nonlinear moment. More generally suppose a
nonnegative jump additive functional Q has jumps <=1 and conditional
expected future mass <=C0 at all stopping times. After Q first reaches
1, its value is at most 2. At every subsequent stopping time the
conditional probability of accumulating another L=2C0+1 units is at
most C0/L<1/2. Each successful crossing overshoots by at most 1.
Strong Markov conditioning therefore gives

    P(Q>2+k(L+1)) <= 2^(-k) P(Q>=1) <= 2^(-k) E Q.                    (UBR4)

For 0<u<1 use P(Q>u)<=min(1,EQ/u). Integrating p u^(p-1)P(Q>u)
over u proves (UBR3), with C depending only on C0. A continuous
accumulation of arbitrarily small jumps does not invalidate the
level argument: the overshoot bound remains <=1. The baseline's
smooth construction is strong Markov, so (UBR2) is available at
these stopping times. Infinite sums follow by monotone truncation.

BPF's ordered-integral lemma similarly gives, for each of

    K = int J dt,  int C_delta dt,  int G_q dt,

the bound

    (E_P K^p)^(1/p) <= C p d0^(1/p),            p>=2.                  (UBR5)

The constants are structural for the fixed horizon and eta, with no
derivative norms. The bounded functional

    S_V = sup_(t<=H)|V(t,Z_t)-A(t)I|^2 <= 1

has E_P S_V<=C d0.

## UBR3. The exact FCD law and composed likelihood

Retain FCD's fast Student g_*(u)=c< u >^(-M), its natural receiver r,
and its fixed constants a_*>0 and eta=rg_*/a_*. The notation g_*
distinguishes this velocity weight from BPF's reward density g(t,x).
For R>=1,

    r_R(v)=R^(-d)r(v/R),       h_R(v)=R^(-sigma)g_*(v/R).

The product h_R(v)r_R(y)dy is a genuine part of the baseline lower
row by exact stable scaling. FCD's initial product tilt and its
ground-state transform yield a conservative equivalent law P_R^h
with path density L_R^h relative to P satisfying

    0<L_R^h<=C_H                                                     (UBR6)

uniformly in R and at every bounded stopping time. This is FCD6:
the initial normalizer a0(R)=int r0(v)g_*(v/R)dv stays above a0(1)>0,
and the ground-state potential has the structural lower bound
-C R^(-sigma). The transformed velocity row is not asserted to be even.

Under P_R^h the designated genuine receiver has constant intensity

    a_R=a_*R^(-sigma),        receiver eta_R(y)=R^(-d)eta(y/R).

Accelerate it, without a cap, by

    c_R=R^(2+sigma),          lambda_R=a_R c_R=a_*R^2.                 (UBR7)

Call the actual resulting law Q_R. On the full marked path space,

    dQ_R/dP = Z_R = L_R^h L_R^acc,
    L_R^acc = c_R^(N_H) exp[-a_R(c_R-1)H].                            (UBR8)

The count is Poisson of rate a_R under P_R^h, and of rate lambda_R
under Q_R. Other physical channels, their full tails, and the entire
physical time interval are retained. The initial spatial/tag factors
remain unchanged; the velocity tilt is exactly the one in FCD.

For every q>1,

    E_P Z_R^q
       = E_(P_R^h) (L_R^h)^(q-1) (L_R^acc)^q
       <= C_H^(q-1)
          exp{a_R H[c_R^q-q c_R+q-1]}.                               (UBR9)

This composition uses the endpoint density before discarding it. It
does not claim that the ground-state change has a bounded inverse.

## UBR4. Optimize the Holder exponent

For log(c_R)>=1 put

    ell_R=1+log(c_R),              q_R=ell_R/(ell_R-1).

Then c_R^(q_R)=e c_R. Thus UBR9 gives

    (E_P Z_R^(q_R))^(1/q_R) <= C exp(C_H R^2).                         (UBR10)

Use the conjugate work exponent ell_R. For every K listed in UBR5,
and also K=Q_V, Holder and UBR3--5 imply

    E_(Q_R) K
       <= C ell_R exp(C_H R^2) d0^(1/ell_R)
       =: F_R(d0).                                                   (UBR11)

The same bound, without needing the ell_R prefactor, holds for S_V
and for any specified [0,1] path error with baseline expectation
<=C d0. A fixed finite collection of such quantities may be summed.

More generally for every fixed k>=1,

    E_(Q_R) K^k
       <= (C k ell_R)^k exp(C_H R^2) d0^(1/ell_R),                     (UBR12)

using the baseline k ell_R moment. Constants can be enlarged to cover
the harmless bounded range of smaller R.

In particular the UNBOUNDED absolute-curvature integral transfers
on the uncapped law. This step is justified by a proved moment
bound, not by bounded-observable total variation.

Whenever d0 downarrow0 and R=R(d0) tends to infinity with

    R^2 log R = o(log(1/d0)),                                        (UBR13)

one has F_R(d0)->0 faster than any fixed polynomial in R. Indeed

    log F_R(d0)
       <= C R^2 + O(log log R) - log(1/d0)/(1+(2+sigma)log R),

and the last negative term dominates the preceding terms. This
recovers the useful CAC slow diagonal without capping the clock.
It does not improve the previously identified microscopic trace
scale or assert that the likelihood clock cost has disappeared.

## UBR5. The full actual changed jump bracket and drift

The optional path functional Q_V is independent of how its compensator
is written. Under Q_R, compensation gives

    E_(Q_R) int_0^H G_new V(t,Z_t)dt
          = E_(Q_R) Q_V <= F_R(d0),                                  (UBR14)

where G_new uses the FULL actual transformed and accelerated jump
kernel. Thus no pointwise comparison of this non-even full kernel
with the old one is required. BPF/UBR11 also pays int G_q V under Q_R.

There is a useful entropy bound on the additional drift. With H(Q|P)
denoting relative entropy on the marked full path space,

    H(Q_R|P)
       = E_(Q_R) log Z_R
       <= log C_H + lambda_R H log c_R
                            - a_R(c_R-1)H
       <= C_H(1+R^2 log R).                                         (UBR15)

The expression uses the actual Q_R count mean lambda_R H.
The negative part of Z log Z is integrable, so this finite upper
bound also certifies finiteness of the entropy.

Let m(dt,de) be the old marked jump compensator and rho(dt,e) its
predictable multiplicative change under Q_R. It includes the
ground-state ratio at every mark and the extra multiplier on the
designated receiver. Its entropy rate obeys

    E_(Q_R) int [rho log rho-rho+1] dm <= H(Q_R|P).                     (UBR16)

One may prove this first on finite marked annuli by the counting
likelihood identity, or by the variational characterization of
relative entropy for predictable counting exponentials, and then
increase the annuli. The omitted initial relative entropy is
nonnegative. Extra independent thinning marks are retained on
both sides. Equivalently, data processing to physical jumps can
only decrease the entropy. The inequality is the direction needed
here and does not assume a finite total old jump rate.

For r>=0,

    (sqrt(r)-1)^2 <= r log r-r+1.

Writing dV(e) for the actual jump increment of the classical
field, Cauchy--Schwarz on the Q_R path/time/mark measure therefore gives

    E_(Q_R) int |rho-1| |dV(e)| dm
       <= [ H(Q_R|P) ]^(1/2)
          [ 2 E_(Q_R) int (rho+1)|dV(e)|^2 dm ]^(1/2)
       <= C [ (1+R^2 log R) F_R(d0) ]^(1/2).                         (UBR17)

This controls the FULL Girsanov correction to the old V drift,
including all large receivers. It establishes its absolute
integrability as well. In the compensated jump formula the new
finite-variation correction is precisely int(rho-1)dV dm; no
symmetric cancellation of the transformed row is assumed.

Consequently, for the classical Y=V-A I, the actual Q_R semimartingale
decomposition has

    E_(Q_R) TV(B_Y^new)
       <= C F_R(d0)
            + C sqrt[(1+R^2 log R) F_R(d0)].                           (UBR18)

The old Y drift is -J+a(I-theta); both absolute integrals transfer
by UBR11 and bounded-error transfer. This proof concerns the
classical finite-cutoff field. It does not silently assert a
classical derivative of its full-mark continuous limit.

## UBR6. Literal broad receiver fidelity and source counts

The uncapped reset intensity is the constant lambda_R. At each
reset, position, physical time, and tag are unchanged, and its
velocity is a fresh eta_R draw. Let

    m_R^V(t,x)=int eta_R(y)V(t,x,y)dy.

The exact Campbell identity is

    lambda_R E_(Q_R) int_0^H
           |m_R^V(t,X_t)-A(t)I|dt
       = E_(Q_R) sum_(reset S<=H)
           |V(S,X_S,V_S)-A(S)I|.                                    (UBR19)

The equality uses the bit affinity after replacing V by V/A
when A>0; more directly, 0<=V<=A makes the absolute value affine
for I=0 and I=1. At A=0 both sides vanish.

Bound the sum by N_H sup|Y|. Since N_H is Poisson of mean lambda_R H,
Cauchy--Schwarz and UBR11 yield, for R bounded below,

    E_(Q_R) int_0^H |m_R^V(t,X_t)-A(t)I|dt
        <= C_H sqrt[F_R(d0)].                                       (UBR20)

This is a literal receiving measure, not a replacement by a
descendant with a different law. Before the reward support A=1,
it is an actual product-birth bit fidelity estimate.

For the seeded cohort weight L_h of HST, now with the actual
uncapped constant rate lambda_R,

    L_h(t)=exp(-t/h)+sum_(S<=t) exp(-(t-S)/h)/(h lambda_R),

and exactly

    E|L_h(t)-1|^2=(1-exp(-2t/h))/(2 lambda_R h).                         (UBR21)

No postcap inverse-intensity correction is present. Weighted
nonnegative work is also legitimate: pathwise

    int_0^H L_h(t) k(t,Z_t)dt
        <= [1+N_H/(h lambda_R)] int_0^H k(t,Z_t)dt.

Apply Cauchy--Schwarz under Q_R and UBR12 with k=2 to the final
integrated work. Since E(1+N_H/(h lambda_R))^2<=C_H(1+h^(-2))
for R>=1, its expectation vanishes on UBR13 for every polynomial
age h=R^(-gamma), gamma>0. This is an unbounded-work statement on
the actual weighted descendant population, beyond HST's bounded
risk comparison. It does not identify the population with its
instantaneous product birth.

## UBR7. Limit order and the exact unresolved trace

For each fixed R select the ground-state and accelerated law
independently of the Bellman cutoff sequence. It is therefore one
unchanged occupation law when delta downarrow0 and epsilon downarrow0.
The GSM/IRB local-uniform V limit and Fatou pass UBR11 to the full
absolute curvature and pass UBR14 to its optional jump-square sum.
The supremum fidelity and UBR19--20 pass by bounded/local-uniform
convergence. UBR18 is asserted as written for the classical
approximants; any requested limiting semimartingale decomposition
must specify its own justified convergence argument.

A specified original true-exit event with small baseline probability
transfers as another bounded path error. No reset-count cap or
artificial receiver cutoff is substituted for that event.

For a native diagonal using a varying j and a varying decoder,
one must retain the established native/classical order. UBR13
quantifies the newly available slow rate selection; it does not
permit choosing R after an uncontrolled individual phase derivative
and then ignoring its likelihood cost.

FCD's Brownian weak limit remains the previously proved weak
limit of these very laws. No new diffusion theorem is needed.
Even with all the V work above, the ACTUAL time-position
occupations have not been proved uniformly integrable or strongly
convergent, and no scale-uniform noisy trace has been obtained.
The stage with no remaining future reset still obstructs a
bounded-Borel free-semigroup Duhamel comparison; its small
probability is not a substitute for paying its derivatives.

Next executable action: test the paid full V curvature, actual
jump bracket, drift and literal broad-source fidelity in a
same-law spatial current or a source-normal trace. A further
weak Brownian approximation would not settle that obligation.
