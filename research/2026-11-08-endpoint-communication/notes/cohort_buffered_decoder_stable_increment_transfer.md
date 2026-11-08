# Buffered spatial decoder transfer without a finite-clock age restriction

Date: 2026-11-08. Author: /root/cohort_decoder.
Abbreviation: BST. Status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
The exact target remains unresolved. This strengthens the age regime of DCT
for its particular spatial decoder. It is not an arbitrary-test comparison,
a common law for the two tags, or a velocity-carrier estimate.

## 1. Frozen input: the native decoder and its buffer

Use the actual OEG laws, full receiving values, true exits and original
parameter order from the companion

    cohort_native_decoder_finite_clock_transfer.md (DCT),
    Git blob 6a2d2cf0e311817e47a958b811053b9b48d06058.

DCT's primary inherited sources and their exact audits are listed there.
Only its deterministic Sections 2--3 and own-law risk are needed here;
its finite-proposal comparison is replaced by the argument below.

For tag i, let U_i be the nonnegative corrected original envelope deficit,
and put

    u_i(t,x)=fint_{B_R} U_i(t,x,c) dc.

On buffered, uncut valid spatial regions, these means are nonnegative and
L-semiconcave in x, with

    L=C_T alpha b,           u_0+u_1>=delta>0.

Here delta=(1-M_(alpha,b,T))/2, with the sufficiently large native index
chosen afterwards. Let A_n(t,x) be one Borel decoder equal to i on
{u_i<=delta/4}; these two sets are disjoint. Define the nested old bad set

    B_i(t)={x outside the buffered old spatial region}
                union {u_i(t,x)>delta/16}.

Let

    ell_*=sqrt(delta/(8L)).

The exact elementary semiconcavity calculation gives

    X_t outside B_i(t),  |z|<=ell_*
                     ==> A_n(t,X_t+z)=i.               (BST1)

The source spatial boxes have enough fixed margin for this displacement
and the supergradient estimate, and then exhaust phase space in the
native-index limit. Their true exit contribution is retained below.
No uniform semiconcavity near the distant cutoff is used.

DCT10 supplies the conservative old-law bound

    E_old := sum_i int_0^T P_i(X_t in B_i(t))dt
       <= C_T[R^sigma D_n/delta+R^(-sigma)] + e_n,       (BST2)

where D_n=alpha(1+b r^(2-sigma))+epsilon_n+eta_n+o_n(1), and e_n is the
nonnegative true-exit/localization allowance. Constants are independent
of core radius r, envelope b>=1 and native index n, with T fixed.

The fixed independent ACTUAL source channel is kappa g(w)dw dt, with
compact support |w|<=B_g and B_g>=1. A birth has causal post-mark weight
0<=a_s<=a_*, and the cohort may impose its actual birth and terminal stops.
The background and inserted laws always use their actual recomputed
feedback after the birth. No future acceptance history is frozen.

## 2. A conditional upper-stable maximal estimate

The following fact is reconstructed directly, rather than obtained by
conditioning on any already revealed inner path. Let V be an actual
velocity process after a stopping time s, whose predictable even row is
bounded above by Lambda_* |w|^(-d-sigma). Its past dependence is arbitrary.
For every a>0 and u>0 within the horizon,

    P(sup_{0<=q<=u}|V_(s+q)-V_s|>a | F_s)
                   <= C min(1,u a^(-sigma)).           (BST3)

The harmless constant convention permits replacing the right side by
C u a^(-sigma). A deterministic forced source mark at s is included in
the starting velocity V_s, not in the later increment.

To prove this, separate marks larger than a/2. Their conditional expected
number on a duration u is at most C u a^(-sigma), so the probability of
any such mark has this bound. The remaining compensated martingale has
conditional quadratic variation at most

    C u int_0^(a/2) rho^(1-sigma) d rho
                    <= C u a^(2-sigma).

Evenness makes its truncated drift zero. Conditional Doob and Chebyshev
bound the probability that this small-mark martingale exceeds a/2 by
C u a^(-sigma). On the event of no large mark this controls the original
increment. Localization and monotone limits give the same estimate for
the literal infinite-activity process. This proof uses only the upper
stable bound and evenness, so the constant is uniform in r and in all
actual coefficient feedback. It also applies conditionally to the
inserted actual future, starting from its genuine postjump phase.

## 3. The two actual endpoint positions are close without equal future rows

Use the independent source Palm insertion representation, as in QPS and
DCT. Fix a deterministic birth time s=t-u and source mark w. Couple the
actual background history with the actual inserted history so that they
agree before s. Their postbirth paths may use a common proposal/core
construction with their respective recomputed acceptances; the estimate
below does not require those acceptances to agree. They may alternatively
use independent fresh postbirth noises conditional on the common past.
Both marginals are the required actual laws.

At birth their positions agree and their velocities differ by w. Exact
kinematics X'=V gives

    |X_t^ins-X_t|
     <= u|w|+u sup_{0<=q<=u}|V_(s+q)^ins-V_s^ins|
                 +u sup_{0<=q<=u}|V_(s+q)-V_s|.         (BST4)

In particular, if u B_g<=ell_*/4, use (BST3) at the threshold
ell_*/(4u) for each of the two increments. A union bound proves

    P(|X_t^ins-X_t|>ell_* | common past, w)
                  <= C u^(1+sigma) ell_*^(-sigma).     (BST5)

Indeed outside those two exceptional events the right side of (BST4) is
at most ell_*/4+ell_*/4+ell_*/4. The source mark is bounded and fixed
before applying the conditional increment estimate.

There is no event excluding outer proposals in (BST5). There may be
arbitrarily many potential proposals, and their acceptance rules may
have changed after insertion. Their total velocity effect, rather than
the number of proposals, is what the upper-stable estimate controls.

## 4. The resulting actual-cohort decoder estimate

For uniform ages on (0,h), define the same actual alive cohort as DCT:

    nu_(i,h)(t)=E_i sum_{s<t, s source}
      a_s 1_{s<zeta_n,t<zeta_n}
       h^(-1)1_{0<t-s<h} delta_(X_t,V_t).

If

    h B_g<=ell_*/4,                                    (BST6)

then, for every 0<=t<=T,

    nu_(i,h)(t)(|A_n(t,x)-i|)
      <=kappa a_*[P_i(X_t in B_i(t))
                           +C h^(1+sigma)ell_*^(-sigma)].       (BST7)

To see this, on the complement of the positional exceptional event in
(BST5), (BST1) makes the inserted decoder equal to i whenever the old
endpoint avoids B_i(t). Thus its error is bounded by that old indicator
plus the positional exceptional indicator. The old marginal is the
actual original conservative law P_i. No estimate of a stopped
likelihood denominator is substituted.

The actual Palm formula then integrates this estimate against kappa,
the source mark law and the age density. Bounded causal weights and true
stops are removed only after taking a nonnegative upper bound. The age
integral of u^(1+sigma) is at most h^(1+sigma)/(2+sigma); its total mass is
at most one even when t<h. This proves (BST7), with no additional initial
time-strip error.

After integration in t and summation over the tags,

    sum_i int_0^T nu_(i,h)(t)(|A_n-i|)dt
       <= C_[T,g,kappa,a_*]
          [R^sigma D_n/delta+R^(-sigma)
                          +h^(1+sigma)ell_*^(-sigma)] + C e_n.  (BST8)

The same conclusion holds for any probability age density supported on
(0,h), with its (1+sigma)-moment in place of h^(1+sigma). For a general
age density k and h_cap=ell_*/(4B_g), split the ages at h_cap:

    cohort error <= kappa a_*[
       P_i(X_t in B_i(t))
       +C ell_*^(-sigma) int_0^infinity u^(1+sigma)k(u)du
       +int_(h_cap)^infinity k(u)du].                  (BST9)

For exponential ages of mean h, the two extra terms are bounded by

    C h^(1+sigma)ell_*^(-sigma)+exp[-ell_*/(4B_g h)].

No damped curvature identity for a general age density is being used.

## 5. Native regime and comparison with the older age gates

The width has the fixed-parameter native limit

    ell_* -> sqrt(D_(b,T)/(16 C_T b)),
    D_(b,T) comparable to log b,

after n goes to infinity and alpha goes to zero as stipulated. Choose a
fixed sufficiently small c>0 and use UNIFORM ages with

    h_b=c sqrt(D_(b,T)/b).                              (BST10)

The choice is made before the native limits and has a strict margin in
(BST6). Then h_b^(1+sigma)ell_*^(-sigma)<=C h_b uniformly for all sufficiently
small alpha and sufficiently large n. There is NO condition involving
h_b r^(-sigma).

Choose r=b^(-a), a>1/(2-sigma), and optimize the receiving radius R in
(BST8), exactly as in OEG. The resulting source-decoder error obeys

    limsup_alpha limsup_n sum_i int_0^T
                  nu_(i,h_b)(t)(|A_n-i|)dt
      <= C_T[(log b)^(-1/2)+sqrt(log b/b)] ->0.          (BST11)

Constants retain the fixed horizon and source parameters. In particular
they do not hide a dependence on the potentially large number of outer
proposals in a source-age interval.

For example, whenever a sigma>1/2,

    h_b/r^sigma = c sqrt(D_(b,T)) b^(a sigma-1/2) ->infinity.

Thus these ages can be much longer than the finite-proposal clock scale
r^sigma. For sigma>=2/3 this happens for every admissible strict choice
a>1/(2-sigma). The result is strictly stronger in its age regime than
the earlier no-background-proposal argument. It does not provide a fixed
positive age independent of b: the native spatial buffer still shrinks.

For exponential ages, one may instead take

    h_b=c sqrt(D_(b,T)/b)/log b.

The tail in (BST9) then tends to zero polynomially in b and the stable
increment term is at most C sqrt(log b/b)/(log b)^(1+sigma). Uniform ages
are used in (BST10)--(BST11) to avoid this extra age-tail choice.

## 6. Paid ancestral weights and finite source genealogies

The comparison also permits a birth weight exp(theta N_(s-))a_s at a
fixed theta>0 for which ESH's actual-law weighted receiving estimate
holds. See DCT Section 6 for the exact premise and its source.

In the Palm coupling the ancestral count N_(s-) is the background count
before the inserted event. It is no greater than the background terminal
count N_t. Therefore the old nested-risk term is bounded by

    E_i[exp(theta N_t) 1_{X_t in B_i(t)}].

For the positional exceptional term, condition on the common prebirth
history and source mark, apply (BST5), and then use

    E exp(theta N_(s-))<=exp[(exp(theta)-1)kappa T].

The weighted upper bound follows with the same age and core regimes.
ESH's weighted own-field and full-curvature budgets pay the old receiving
risk, while its finite source-rate tilt gives the same stable upper
velocity tails and vanishing true-exit allowance. All constants may now
depend on theta, with the admitted tilt fixed before the native limits.

No tilted future is inserted into the definition of the original cohort.
The argument bounds its actual ancestral weights. The finite-genealogy
consequences follow from ESH's elementary binomial bound, with their stated
order-dependent constants.

## 7. The remaining communication obligation

BST concerns a particular common spatial decoder, on each tag's OWN
actual cohort. It does not produce a common spatial component between
the two tags, identify a velocity-affine carrier, or compare arbitrary
Borel velocity events.

Although the additional positional error in (BST11) is O(h_b), the old
post-gap decoder risk is still of order (log b)^(-1/2). It is not o(h_b):

    (log b)^(-1/2)/h_b is comparable to sqrt(b)/log b ->infinity.

A source-current identity that divides the total decoder error by age
therefore remains unpaid. The improved age does not close QPD's carrier
condition e_r=o(h), and no fixed-positive-age communication theorem is
asserted.

The next executable test is to seek an actual communication identity using
the buffered decoder and the source-sensitive phase deficit without this
first-order loss. If it instead requires an affine carrier, that carrier
must be proved for the unobserved physical velocity with a compatible
quantitative error; spatial decoding alone is insufficient.
