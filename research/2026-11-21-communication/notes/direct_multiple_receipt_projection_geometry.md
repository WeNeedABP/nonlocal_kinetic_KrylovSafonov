# MTP36 — Multiple true receipts and the number of free projection parameters

21 November 2026 UTC. Author: `/root/direct_proof`.
**Exact geometric and analytic scope test; no counterexample to an actual
full-row kinetic law or to the target theorem is asserted.**

ASH29's final intercept argument has one freely averaged receiving
velocity and one physical receipt time. Earlier true refreshments do
not, by themselves, create another independent projection factor.
This note identifies exactly what a successful three-receipt extension
would have to prove. It also shows that the marginal inputs currently
used by ASH cannot yield the proposed improvement.

## 1. The actual final-record operator is unchanged by its preparation

Let a genuine last receiving channel have density `rho(w) dw dt`,
independent of the predictable prehistory after a stated nonnegative
predictable gate. Its actual position before and after that mark is
the same `X_t`. Let `mu_t(dx)` denote the resulting preposition
submeasure, including any already made preparation receipts and
their retained weights. For the full free-characteristic label

    b=X_t-t w,

the last-record compensator is exactly

    rho(w) dw dt mu_t(dx),       b=x-t w.                 (P1)

Thus the time-erased intercept measure at each final receiving velocity
is

    A_w = integral_I (x -> x-t w)_# mu_t dt/|I|.          (P2)

This statement is conditional on the channel and domination hypotheses
actually proved in a given construction. It does not assert that a
future-conditioned restriction is a predictable channel. ASH29 first
computes the true compensator, and only then takes its positive lower
submeasure on the good event; that order remains necessary.

All previous receipts have entered `mu_t`. Formula P2 itself contains
only one explicit scalar parameter multiplying the final independent
receiving velocity. In particular, applying its Fourier argument
unchanged, however many previous receipts were made, gives

    avg_(K<|w|<2K) integral |Ahat_w(xi)|^2 dxi
       <= C/K integral_I integral |muhat_t(xi)|^2
                                      |xi|^(-1) dxi dt. (P3)

The same formula holds for a signed difference of two such families.
The bound follows from the density `C/(K|xi|)` of `w.xi` and the
one-dimensional Plancherel identity in t. It is not an assertion that
one-dimensional projection is the only possible proof for genuine
descendants. It identifies the gain furnished by this particular
output and this particular marginal input.

## 2. The hoped-for two-parameter analytic lemma is valid

Suppose instead one had a family `nu_(s,t)` of finite measures
INDEPENDENT of two averaging velocities u,w, and outputs

    A_(u,w) = integral_J integral_I
                    (x -> x-s u-t w)_# nu_(s,t) ds dt,  (P4)

with normalized bounded time intervals. Applying the same scalar
projection-density estimate twice and then two-dimensional Plancherel
gives, for d>2,

    avg_u avg_w integral |Ahat_(u,w)(xi)|^2 dxi
      <= C/(K_1 K_2) integral_(J x I) integral
                   |nuhat_(s,t)(xi)|^2 |xi|^(-2)
                                                  dxi ds dt. (P5)

For d=2, use P5 only on `|xi|>=1` and pay lower frequencies by total
mass. If the inputs have uniformly bounded gamma-Riesz energy with
`gamma>d-2`, their high-frequency part above N is at most
`C N^(-(gamma-d+2))`. If the spatial input supports are bounded, each
output lies in a bounded-radius neighborhood of a two-parameter
parallelogram, of volume at most `C(1+K_1)(1+K_2)`. The square-root
volume factor then cancels the two large-shell factors as in ASH29.
Consequently a literal two-independent-parameter version of ASH would
indeed lower its preparation-energy threshold from `d-1` to `d-2`.

This is an analytic statement with a stronger independence hypothesis;
it is not a statement about the actual three-receipt law.

## 3. Where that independence fails for actual descendants

Write three actual receipt times as `S_1<S_2<S_3` and their full
receiving velocities as `u_1,u_2,w`. The identity `X'=V` alone gives

    X_(S_3)-S_3 w
       = X_(S_1)-S_1 u_1
         +S_2(u_1-u_2)+S_3(u_2-w)+E,                 (P6)

where the exact error is

    E = integral_(S_1)^(S_2) (V_l-u_1) dl
        +integral_(S_2)^(S_3) (V_l-u_2) dl.            (P7)

Thus ideal flights DO have two distinct time coefficients; there is no
algebraic assertion that all flight directions are collinear. The
problem is probabilistic. The second receiving velocity `u_2` is an
input to the unchanged later law. Conditional on its value, every
later row, later path, later first-tag survival gate, and the second
term in E may depend on `u_2`. A product receiving density at `S_2`
does not remove this dependence after that receipt.

After disintegrating the actual law, its Fourier amplitude is therefore
of the form `f_(s,t,u_2)(xi)`. Averaging the final w still gives P3,
but an additional average in `u_2` is NOT a time-Fourier transform of
one function independent of its evaluation frequency. P5 cannot be
applied to it. A non-Markov predictable row only strengthens the need
to retain the full intervening history; assuming a Markov row would
not itself restore the missing independence.

A small good-flight error is not enough to repair this at all Fourier
frequencies. For example, at a specified nonzero frequency xi a
translation of magnitude at most `2*pi/|xi|` can multiply an amplitude
by `exp(i s u.xi)`: take the translation parallel to xi with scalar
phase `s u.xi` reduced modulo `2*pi`. Such a translation preserves
all Riesz energies, is arbitrarily small in weak transportation at
large `|xi|`, and cancels the first putative oscillatory factor exactly.
This is an analytic diagnostic of the proposed inference, not a claim
that a full kinetic row realizes that family.

Any valid multi-receipt upgrade must therefore provide a new estimate
on this actual parameter-dependent descendant amplitude, or a
different actual output with two genuinely free receiving parameters.
Neither follows from the original product receiving compensator.

## 4. Sharpness of the currently available marginal input

Here is a compact positive-measure example showing that uniform
gamma-energy and arbitrarily good weak closeness to a common smooth
preparation do not improve P3 when `0<gamma<d-1`.

Fix `beta` with `gamma<beta<d-1`. Choose a compact probability eta in a
small ball, supported on a set of Hausdorff dimension beta and with
finite gamma-Riesz energy. A separated self-similar Cantor measure of
dimension beta, or a product with an integer-dimensional cube when
needed, supplies this standard explicit construction. Its mass bound
`eta(B_r)<=C r^beta` proves the finite gamma-energy by the layer-cake
integral. Let nu be normalized Lebesgue measure on the unit cube.

Partition that cube into `N^d` equal subcubes of side `h=1/N` and place
a copy of `h eta`, of probability mass `N^(-d)`, near the center of
each subcube, with support radius at most `h/10`. Let mu_N be their sum.
Then

    |muhat_N(xi)-nuhat(xi)| <= C min(1,|xi|/N),
    I_gamma(mu_N) <= C_(d,gamma,eta),                 (P8)

uniformly in N. The first estimate couples each subcube's Lebesgue
mass with its central copy. For the energy, same-copy contributions
sum to `N^(gamma-d) I_gamma(eta)`. Distinct subcubes at lattice distance
k are separated by a constant times `k/N`; the bound

    N^(gamma-d) sum_(1<=k<=C N) k^(d-1-gamma) <= C

pays all their contributions. These computations also cover the
finitely many neighboring subcubes because of the fixed central
support margin.

Set `mu_t=mu_N` and `nu_t=nu` for every t in I. The input supports are
uniformly bounded, both families have uniform gamma-energy, and P8 is
the same low-frequency closeness type used in ASH29. Nevertheless, for
EVERY fixed w the measure

    A_(N,w)=integral_I (x -> x-t w)_# mu_N dt/|I|

is singular with respect to d-dimensional Lebesgue measure. Indeed its
support is the Lipschitz image of `supp(mu_N) x I`, whose Hausdorff
dimension is at most `beta+1<d` for this self-similar/product support.
In contrast

    B_w=integral_I (x -> x-t w)_# nu dt/|I|

has a bounded Lebesgue density, since it is a probability average of
translated unit-cube densities. Hence

    ||A_(N,w)-B_w||_TV=2                             (P9)

for every w and every N, using the absolute-measure convention in
ASH29. Thus P8 and a finite number of unnamed preparation operations
cannot imply its TV conclusion below the one-time energy threshold.

This is NOT a full-row kinetic counterexample: `mu_t=mu_N` is merely
an analytic input family. In particular no law with `X'=V`, no native
height, and no receiving-source trace are asserted for it.

## 5. A separate universal-potential caveat

The familiar constant isotropic-row sign range
`0<gamma<d-sigma` does not by itself establish the all-row preparation
inequality used in ASH29. At `y=e_1`, write

    Delta_gamma(w)=|e_1+w|^(-gamma)
                   +|e_1-w|^(-gamma)-2,
    P_gamma=integral (Delta_gamma)_+ |w|^(-d-sigma)dw,
    N_gamma=integral (Delta_gamma)_- |w|^(-d-sigma)dw.

For `0<gamma<d` and `0<sigma<2`, these two integrals are finite and
strictly positive. Finiteness follows from the quadratic paired
expansion at zero, local integrability at the two shifted
singularities, and the integrable stable tail. Strict positivity of
P_gamma follows from a sufficiently small radial cone, since the
quadratic coefficient is
`gamma[(gamma+2)w_1^2-|w|^2]`; strict positivity of N_gamma follows
from sufficiently large marks, where Delta_gamma tends to -2.
The even row that equals Lambda on the positive set and lambda on
the negative set has

    L_k |.|^(-gamma)(e_1)
                        =(Lambda P_gamma-lambda N_gamma)/2. (P10)

For a sufficiently large contrast this is positive at each specified
gamma, including a gamma in the constant-row superharmonic range.
This observation does not rule out choosing another exponent or an
averaged actual-law preparation estimate. It prevents importing the
constant-row range as the universal drift inequality without a proof.

## Conclusion and next executable obligation

A successful two-time projection estimate would have exactly the
desired `d-2` energy threshold. The actual three-receipt expansion
does have two time variables, but only the final receiving velocity is
free of the later-law amplitude. The precise new obligation is a
same-law bound for the `u_2`-dependent amplitude in P6--P7 (with all
survival gates and receivers retained), strong enough to replace the
missing second Plancherel step. Marginal Riesz energy, weak flight
closeness, and product birth velocities alone do not provide it.

## Exact source checked

ASH29, `research/2026-11-18-morning-continuation/notes/
root_all_dimension_small_order_original_holder.md`, blob
`4cb588b3b00b872aac4c22cea02941683ebfabaa`, especially §§2--4.
The present note does not modify that established small-order theorem.
