# Independent audit of the full-path thinning logarithm

Date: 2026-11-01. Reviewer: `/root/audit_root`.

VERDICT: **NO_GAP_FOUND** in the stated auxiliary scope.

Frozen source: `root_shot_noise_sharpness.md`, Git blob
`8e4df00dfa5ba425262c28a491b1a8a52b7d4122`.
The complete source was read before forming this verdict. No preceding
audit of this note or asserted verdict was used. The related LRC and SDE
proofs were subsequently read to check the observation and entropy scope.
This is an independent mathematical reconstruction, not formal verification.

## Exact scope

The verified assertion is SN9--10 for a deterministic additive stable
small-jump law, independent auxiliary thinning seeds, all accepted births,
the COMPLETE unmarked jump history, and expectation under the ORIGINAL
unmarked probability law. The receiver is fixed before the limit h to zero.
For each fixed t>0 the coefficient is exactly beta/sigma.

This does not establish a lower bound for a phase-observed logarithm, a
source-weighted logarithm, a recent-to-old entropy, a physical current, or
the unrestricted Holder target. In particular, the weight `2-F_t` in the
denominator does not change the measure under the expectation in SN9.
Integrating the same logarithm under the unnormalized whole-population
measure would be a different assertion and requires its weight explicitly.
The note's phrase "old path measure as reference" is correctly understood
as identifying the ratio's denominator, not silently changing that expectation.

## Fresh-seed product, including infinitely many original jumps

For the normalized density, `c_beta=beta/S_(d-1)` and
`a=q beta/(lambda S_(d-1))`. Thus `0<q<=lambda S_(d-1)/beta` suffices
for the stated `a<=1`. Conditional on the original path, let B_u be its
independent Bernoulli selected indicators. Campbell's formula gives

    E sum_(u<=T) p_u=qT.

Consequently `sum p_u<infinity` almost surely. Conditional
Borel--Cantelli shows that only finitely many B_u are one, even though
the original path has infinitely many small jumps. Its conditional
generating product is

    E[2^(-N_t) | original path]=product_(u<=t)(1-p_u/2)=F_t>0.

The product is positive because `-log(1-p/2)<=p` on [0,1]. Directly,
each selected birth subtracts exactly its mass `W_(u-)/2` from W, so

    C_h(t)=W_(t-h)-W_t.

Taking conditional means proves `c_h=F_(t-h)-F_t` without needing to
enumerate all original jumps in temporal order. Equivalently, finite
small-jump truncations give the claimed telescoping sum and converge by
the summability above. Both proofs retain the dependence of older weights
on every earlier selection and verify the factor one half.

## Pushed Levy measure and the stable constant

Write `m=sigma+beta`, `theta=sigma/m`, and `k=a/2`. The inverse of
`g(r)=-log(1-k r^m)` is

    r(y)=[(1-exp(-y))/k]^(1/m),
    0<y<g(1)=-log(1-k).

Changing variables in `lambda S_(d-1) r^(-1-sigma)dr` gives the EXACT
Levy density

    nu_Y(dy)=[lambda S_(d-1)/m] k^theta
               exp(-y)(1-exp(-y))^(-1-theta)dy,
                 0<y<g(1).

It is asymptotic to the density in SN2. In particular the index is
`sigma/(sigma+beta)`, with no dimension left in the exponent. Also

    integral_0^infinity (1-exp(-v))v^(-1-theta)dv
                      =Gamma(1-theta)/theta.

Multiplying by the Levy-density coefficient gives exactly

    c_theta=[lambda S_(d-1)/sigma](a/2)^theta Gamma(1-theta).

The comparisons `k r^m<=g(r)<=2k r^m` give both sides of SN5. The
upper estimate for small u uses `phi(u)<=u E Y_1<=C u^theta`; the
lower estimate on the bounded interval of u between 1 and a chosen
large threshold follows from positivity and continuity. There is no
hidden drift or killing term in Y.

## Fragile step reconstructed: convergence of logarithmic expectations

Convergence in distribution of `Z_h=Y_h/h^(1/theta)` alone would not
justify SN8. Here the two uniform moment estimates do justify it.
For every r>0 the negative-moment formula gives

    E Z_h^(-r)
      =h^(r/theta)/Gamma(r) integral_0^infinity
                    u^(r-1)exp(-h phi(u))du.

The integral over (0,1) is at most 1/r. On (1,infinity), substitute
`v=h^(1/theta)u` and use `phi(u)>=c u^theta`. The prefactor cancels
exactly, leaving an integrable, h-independent bound. Thus all negative
moments are uniformly bounded for 0<h<=1.

For 0<p<theta<1, the fractional moment formula and
`1-exp(-h phi(u))<=min(1,C h u^theta)` give

    E Y_h^p<=C h^(p/theta),
    sup_(0<h<=1) E Z_h^p<infinity.

For any fixed such p and any r>0, set `L_h=log Z_h`. For example,

    E[(L_h)_+ 1_((L_h)_+>K)]
      <=[sup_(x>K) x exp(-p x)] E Z_h^p ->0,

uniformly in h; replace p and Z_h^p by r and Z_h^(-r) for the
negative part. This proves uniform integrability of both logarithmic
parts. The Laplace limit has neither an atom at zero nor infinite values,
and Fatou gives it the same finite moments. Therefore

    E log Z_h -> E log Z.

As an optional constant check, the stable Mellin formula yields

    E log Z=(log c_theta)/theta
                         + EulerGamma(1/theta-1).

The proof only needs its finiteness, not this closed form.

## The leading coefficient and the negative part

Let `D_h=Y_t-Y_(t-h)`. The elementary bounds

    exp(-y)<= (1-exp(-y))/y <=1

show that replacing `log(1-exp(-D_h))` by `log D_h` changes its
expectation by an amount between `-h E Y_1` and zero. Hence

    E[-log R_h]
      =E Y_(t-h)+E log(2-exp(-Y_t))
           +(1-1/theta)log h-E log Z+o(1).

Since `1/theta-1=beta/sigma`, this is SN9 with exactly the stated C_t.
The old-population factor is evaluated at t and remains between 1 and 2;
the finite-mean older factor converges to `E Y_t`.

Finally `R_h<=D_h/h`. For any 0<p<theta,

    E R_h^p<=C h^(p(1/theta-1)) ->0,
    E log_+ R_h <= E R_h^p/p ->0.

Thus passing from the signed negative logarithm to its negative part
does not alter even the constant term. SN10 is verified.

## Why endpoint entropy does not inherit this lower bound

Under the original law, the phase ratio is the quotient of the two
conditional expectations of `c_h/h` and `2-F_t`. Equivalently it is
the conditional expectation of R_h under the whole-population path
measure. Conditional Jensen can bound a convex negative-log functional
from above after this observation. It cannot recover a lower bound
from the full-path divergence.

Moreover SDE controls a recent-weighted positive entropy under a
different, explicitly additive Gaussian-clock representation. Its
complete non-A clock retains atom times and sizes but averages over the
Gaussian endpoint marks. The full unmarked jump path in SN reveals the
actual velocity increments. These are different observations and
different logarithmic functionals. No transfer between them is used
in SN1--10, and no contradiction is present.

The whole spacetime carrier and all-mark acceptance are material:
there is no source escape or transverse selection in this example.
The result calibrates the intermediate full-history estimate only.
