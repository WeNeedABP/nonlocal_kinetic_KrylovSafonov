# Independent audit: fixed Bellman envelope, finite-rate controls, and final counts

Date: 2026-11-13. Reviewer: /root/native_communication.
Exact FRT v1 source blob:
`8043f6a74c4fccd4a6772301cd2063ccba6fdb4a`.
Intended source:
`research/2026-11-13-continuation/notes/fixed_bellman_finite_rate_laws_and_counted_sources.md`.

Supporting source text read:
IRB v1 `cc549deae27a08acc7e6b4fc69692714527c0c41` and
GSM v2 `56bc611c05c4d75045a0b37a1f0ff2e354fced1a`.
Their existing classical constructions and native W inputs are inherited
premises of this addendum; this is not a new complete audit of those notes.

## Verdict and exact scope

**NO_GAP_FOUND in the stated FRT v1 auxiliary theorem.**

The new fixed finite-rate control class admits the asserted actual
change of law. The strict-interior margin pays curvature and pre-reward
jump energy for the same cutoff-limit Bellman function on each fixed
changed occupation. Tilting a genuine marked channel transfers those
bounds with its final continued count, as claimed. The descendant
budgets use the actual product source and the unchanged future law.

No structural spatial overlap lower bound or unrestricted large-rate
linear transfer is established. The cutoff modulus and strict margin
are essential. FRT does not justify an arbitrary triangular sequence
of changing controls or a replacement of the spatial decoder by a
test from another law.

## 1. Finite-variation likelihood

Let the baseline jump compensator be q_*(t,Z_-,w)nu(dw)dt.
The structural lower bound on q_* and |b|<=eta'<eta ensure
1+h=1+b/q_* is bounded away from zero. Consequently

    |log(1+h)|<=C|h|,
    integral |h|q_*nu=integral |b|nu<=M.

The expected sum of absolute jump logarithms on [0,H] is finite.
Thus the logarithmic jump sum is absolutely convergent almost surely;
the compensating integral is absolutely finite as well.

For a finite annular cutoff, its stochastic exponential is a true
likelihood. Its squared exponential identity gives

    E L_t^2<=exp(CMt),

because h^2 q_*<=C|b|. The bound is uniform in the cutoff and,
conditionally on any starting state, has the same constants.
Absolute convergence of the jump logarithms and drift integrals gives
almost sure convergence of the annular exponentials; the uniform
L2 bound then gives L1 convergence and conditional mean one.
This proves the stated true likelihood, without treating convergence
in probability alone as sufficient.

Under the changed measure, the compensator is (q_*+b)nu dt.
The canonical small-mark drift changes by

    integral_{|w|<=1} w b(t,w)nu(dw).

It is absolutely convergent under FRT2 and equals zero by evenness.
Thus the new generator has exactly the displayed even row and
X'=V. The argument applies to predictable history-dependent b
evaluated by the same functional on the canonical history; no
Markov assumption on that control is needed. Tag blindness is
retained, and the initial joint law is unchanged.

FRT2's uniformly vanishing small-mark mass is not needed merely to
define the finite-variation likelihood; it is used essentially in
the later cutoff mismatch. For the large annular cutoff, bounded b
and the finite large-mark nu tail suffice.

## 2. Exact Bellman identity on the changed occupation

At fixed n, the classical equation is

    (T+L_q*)V_n+J_n V_n=-a theta,   V_n(H)=0.

On the actual q_*+b law its drift is
-a theta-J_n V_n+L_b V_n. Bounded V_n, the fixed-n bounded
generator terms, and localization give Dynkin's formula through
the full tail. Hence

    E_b integral (J_n V_n-L_b V_n)
        =E V_n(0,Z0)-E_b Y.

Both expectations differ from E I by at most their FRT1 deficits,
giving FRT4. This uses the new law itself; the old occupation has
not been substituted.

The nonlinear square-root bound gives, on |w|>=delta_n,

    J_n V_n >= (eta/2) A_(V_n,>=delta_n)-C epsilon_n.

The same truncated part of L_b has absolute value at most
(eta'/2)A_(V_n,>=delta_n). On the omitted small marks, the range
0<=V_n<=1 gives |delta_w^2 V_n|<=2, and therefore

    |L_b^(<delta_n)V_n|
        <=integral_{|w|<delta_n}|b|nu<=omega_b(delta_n).

This establishes the pointwise strict-margin lower bound and FRT5.
No Hessian norm enters that omitted-mark estimate.

IRB/GSM local uniform convergence of V_n to V_infinity was proved
with the baseline and reward fixed. The b law is also fixed as n
varies. Fatou therefore applies on the one measure
dt Law_b(Z_t)(dz)nu(dw), yielding FRT6. The requirement to fix b
before this passage is mathematically substantive.

## 3. Pre-reward variation, fidelity, and complete jump energy

Before T1 the reward vanishes, so the classical drift is
B'_n=-J_n V_n+L_b V_n. The strict-margin estimate gives its
pointwise upper bound C epsilon_n+omega_b(delta_n).

For its expected absolute variation, first bound

    E_b integral |L_b V_n|
      <=(eta'/2)E_b integral A_(V_n,>=delta_n)
                         +H omega_b(delta_n).

Then use FRT4 to bound the separate nonnegative integral of J_n.
Their sum bounds E_b integral |B'_n| and proves FRT7.
The argument legitimately uses the whole-horizon nonnegative
estimates before restricting to the pre-reward interval.

Because I belongs to the initial sigma field and is a bit,

    |V_n-I|=I+(1-2I)V_n.

The martingale has zero expectation after multiplication by the
bounded initial factor 1-2I. Initial near-bit error plus the
expected drift variation therefore bounds the fidelity at every
t<=T1.

The bounded square identity gives

    E_b sum_{s<=T1}|Delta V_n(s,Z_s)|^2
      =E_b(V_n(T1,Z_T1)-I)^2-E(V_n(0,Z0)-I)^2
         -2E_b integral (V_n-I)dB_n.

Use (V_n-I)^2<=|V_n-I| and the variation bound to obtain FRT8.
Compensation of this actual optional jump sum yields precisely
the full kernel q_*+b, including every large mark. At Lebesgue
times V_t and V_(t-) coincide; the compensator integrand is
understood predictably.

Pointwise convergence at every finite receiving state, bounded
convergence for fidelity, and fixed-law Fatou for the nonnegative
jump integrand yield FRT9. For each n,
V_n(t,Z_t)-(C epsilon_n+omega_b(delta_n))t is a supermartingale
before T1. Conditional bounded convergence proves the limiting
supermartingale inequality. Continuity of V_infinity and cadlag
paths supply its right-continuous version.

FRT correctly does not identify a classical transport derivative
of V_infinity from this argument.

## 4. A genuine finite receiving channel

For r(v)=c_m<v>^(-d-sigma), g=c r, the inequality

    |w|<=2<v><v+w>

and its reflected version show that

    |w|^(d+sigma) g(v)[r(v+w)+r(v-w)]<=C c.

Taking c small makes a_ch<=q_* as asserted; it can equally be
taken smaller to preserve a structural positive residual floor.
The physical channel density is even in w and has total rate

    integral g(v)[r(v+w)+r(v-w)]dw=2g(v)<=ell_*.

There is also a direct way to fix this channel without constructing
a new residual SDE: give each actual baseline jump an independent
uniform mark and retain it with predictable probability
a_ch/q_*. A second mark separates its product and reflected
parts in their exact density proportions. Predictable marking
preserves the already constructed baseline law, gives the
displayed finite channel compensator, and makes the product half
exactly g(v)r(y)dy.

This marking argument supplies the actual channel needed by the
proof even without invoking a separate realization of q_*-a_ch.
The note's c-small choice also permits the stronger residual-floor
construction if desired.

For b_gamma=(gamma-1)a_ch, FRT11 gives a strict-interior control.
Its absolute mark mass is (gamma-1)2g(v), uniformly bounded.
The physical density j(v,w) is uniformly bounded near w=0, so
its mass in |w|<delta is O(delta^d), uniformly in the sender.
Thus FRT2 holds.

## 5. Final-count likelihood transfer

On the marked baseline space the stochastic exponential

    L_H^gamma=gamma^(N_H)
              exp[-(gamma-1)integral_0^H 2g(V_t)dt]

changes only the chosen channel intensity from j to gamma j.
The residual channel, all its jumps, and the initial tagged law
are retained. Bounded channel intensity gives a true likelihood
with every fixed moment.

For any nonnegative functional of the full marked path and initial
tag,

    E_0 gamma^(N_H)G
      =E_(b_gamma) exp[(gamma-1)integral_0^H 2g(V_t)dt]G
      <=exp[(gamma-1)ell_*H]E_(b_gamma)G.

No predictability of G is required for this identity. It applies
in particular to a time-t field error multiplied by the FINAL
continued count N_H. This is the reason FRT13 can justify its
stronger count convention; it is not an exchange of an optional
final count with a predictable incoming count in a product rule.

Apply FRT6 and FRT9 on this exact b_gamma law to obtain FRT14.
For the optional jump-energy functional, first transfer the
whole path functional, then compensate under the changed law.
That compensator is q_*+b_gamma, exactly the one in FRT9.
There is no missing final-count correction.

## 6. Actual source descendants and their chronology

Predictable marking of the product half gives the exact colored
birth measure

    Sigma_i(ds,dx,dy)
      =E_0[1_(I=i)g(V_s)delta_(X_s)(dx)]ds r(y)dy.

The baseline is a deterministic time-inhomogeneous Markov law
constructed at the fixed smooth index. At each marked product
event its future, conditional on the actual postjump state,
is the same full baseline continuation. The initial tag remains
part of the conditioning and is not resampled.

Campbell disintegration therefore identifies the source-born
descendants with these actual futures, including later product
events and all unmarked jumps. Pathwise,

    sum_{product S<=H} integral_S^H A_V(t,Z_t)dt
         <=N_H integral_0^H A_V(t,Z_t)dt,

and, for deterministic t<=T1,

    sum_{product S<=t}|V(t,Z_t)-I|
         <=N_H |V(t,Z_t)-I|.

The elementary bound n<=C_gamma gamma^n and FRT14 prove
FRT16--17. Multiple sources are intentionally counted; the
formula is not restricted to a first source. These are actual
work/fidelity upper bounds and imply no lower overlap by
themselves.

## 7. A further literal-birth consequence, with proof

The following consequence is not needed to certify FRT, but is
available from its checked bounds and may be useful in continuation.

For any u(v) in [0,1], a bit i, and every w,

    |u(v+w)-i|+|u(v-w)-i|
       =2|u(v)-i|+(1-2i)delta_w^2 u(v).

Multiply by g(v)r(v+w) and integrate w. Positivity gives

    g(v) integral r(y)|u(y)-i|dy
      <=2g(v)|u(v)-i|
         +integral g(v)r(v+w)|delta_w^2 u(v)|dw
      <=2g(v)|u(v)-i|+C A_u(v).

The final bound uses the same structural channel domination.
Apply it to V_infinity at each actual pre-reward sender,
then use FRT6 and FRT9. One obtains

    E_0 sum_{product S<=T1}
       |V_infinity(S,X_S,V_S)-I|<=C D.

This is the actual postreset value at the literal product birth.
It needs neither a limit of positive-age Borel normal traces nor
a new law; V_infinity is the same globally bounded continuous
function throughout. It is a field-specific receiving estimate,
not a generic statement for an unrelated Borel test.

## 8. Unresolved step

The checked theorem transfers the same Bellman field's full work
and bit fidelity to fixed finite-rate interior laws and to
counted actual source descendants. It supplies no uniform
common component for the two spatial descendant measures.
A source/transport argument producing such a component, or a
different closing native estimate, remains necessary.
