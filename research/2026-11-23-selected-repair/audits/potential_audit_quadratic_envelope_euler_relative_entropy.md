# Audit of QER37's actual Euler relative entropy

Date: 23 November 2026 UTC. Reviewer: `/root/repository_history`.
Source reviewed: `../notes/challenge_quadratic_envelope_euler_relative_entropy.md`,
exact Git blob `ea9beca66786d691b30a2857554ed377b1b197bb`.
Verdict: **NO_GAP_FOUND** in the declared same-prior entropy and weighted
gradient scope. This is a written independent check, not formal verification.

## Scope and shared input

I authored QSE37, which supplies the quadratic source objective and
its stationarity. I did not derive QER's source-mismatch entropy sign
or its conditional power interpolation before reading this source.
The root's credited gradient application was also checked independently.
Thus the new entropy argument is independently reviewed, while its
QSE variational input is my own earlier work.

The proof retains one actual prior, the same optimized source features,
and their exact Euler conditionals. It does not make a Gaussian
conditional-law substitution or assert a complete current estimate.

## Reconstructed entropy identity

The Radon--Nikodym derivative of Pi with respect to Theta is
`s^(m-2)R^(p-1)=(s/f)^(m-2)`. The use of UNNORMALIZED entropy is
essential: its mass correction is `-(N-S)=-Z_s`, exactly as E5
states. The integrability check is valid since
`C|log s|=k s(v-s)|log s|<=k/e`, and `f^2|log f|` is uniformly
bounded for `0<=f<=1`. A zero slot has zero measures throughout.

At a fixed actual base posterior, take `Y=s^2`,
`a=(E Y^(1/p))^p`, `r=1/p`, and `X=Y/a`. Then `E X^r=1` and
`delta=a-EY>=0`. The scalar inequality
`x log x<=(x^r-x)/(r-1)` follows from the elementary power tangent
inequality for log. Multiplication by a and the identity
`a(EX-1)=-delta` give E6 with the correct sign of `log a`.
Since `delta<=a`, replacing `log(1/a)` by `log(1/delta)` is an
upper bound. Integrating on the TWO output spaces, of total reference
mass 2M, gives exactly E7, including its factor one half from
`s^2 log s=(Y log Y)/2`.

## The native source mismatch and exact cancellation

I re-expanded E8 using `t=c s`:

    C-s^2=k s v-(k+1)s^2
          =[(k+1)/c^2]t(v-t).

The positive region of `t(v-t)log t` is exactly `v<t<1`.
There it is at most `(1-v)t|log t|<=(1-v)/e`. On the other
two regions the sign is favorable. At v=0 the source term is zero.
Because the original v_0,v_1 are disjoint, the sum of the active
`1-v_i` contributions is bounded by the SINGLE gray defect
`1-v_0-v_1`; one must not replace it by two independent defects.
The remaining constant logarithm is `-log(c)Z_s`. This verifies E9.

Finally `p(m-2)=2(1-p)`. The `p/(1-p)` term from E7 contributes
`+p Z_s`, which cancels the `-p Z_s` from the unnormalized entropy
in E5. The signs and coefficients in E10 therefore check exactly.
The monotone shorthand E11 follows from QSE's `Z>=c Z_s` after
choosing the constant inside the logarithm large enough on the
bounded range of Z/M. No nonzero additive mass defect is hidden
in this step.

## Conditional law and weighted gradient

The entropy chain rule in E12 uses the actual source marginal
`C mu` versus `s^2 mu`, followed by the actual rho versus the
original Gaussian K_z. Its source term is nonnegative; thus the
conditional entropy is genuinely bounded by E10. Gaussian entropy
to mean gives E13 with the natural covariance Sigma, because
Gamma=p Sigma. This does not identify rho with a Gaussian.

Differentiating `s+(B/k)s^(m-1)=v` gives E14. In E15 the first
coefficient is obtained from

    sup_(chi>=0) chi k^2/[k+(m-1)chi]^2=k/[4(m-1)].

The factor two from splitting the square produces the displayed
`k/[2(m-1)]`. The other coefficient is at most `2/(m-1)^2`.
Using the exact Gaussian derivative of B and entropy to mean then
gives E16, since `eps^2/p<=C p` on the declared p band.
All zero-feature and fixed-native-stage qualifications are adequate.

## A valid additional consequence, and its limit

The same entropy bound also controls the FULL second Gaussian score
moment, not only its mean. For a standard Gaussian reference the
entropy variational inequality with test `|xi|^2/4` yields

    E_rho |xi|^2<=4 Ent(rho||K_z)+2n log 2.

Multiply by p C, sum both slots, and use E11-E12 together with
`sum int C=sum N_i<=2M`. Thus

    p sum_i int C_i E_(rho_i)|xi|^2 dmu
            <=C_k[Z log(e C_k M/Z)+G_v+pM].

This is an immediate corollary of the audited proof, with every
weight unchanged. It is not a bound for a full finite-shift
exponential moment, nor does it control the source-adaptation
remainder of QSE Q18 by itself. The source correctly retains those
remaining small-mark/current obligations.
