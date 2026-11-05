# Retaining the exponential gradient gain at a quadratic logarithmic contact

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Status: exact native contact inequality; independent audit requested.
Abbreviation: RCGC. This does not close the original Hölder problem.

JCR and IWB use the valid lower estimate
`exp(-b|w|^2)cosh(p.w)>=exp(-b|w|^2)`. Retaining the discarded factor
gives an additional coercive term, exponential in the actual quadratic
velocity penalty. It can be combined with JCR's common-receiver term
while preserving both original marginal rows exactly.

Inputs read in full: JCR, `challenge_coupled_deficit_logarithm.md`,
`190197575e994ad06b7d97e9f23a8d0f7e003967`; IPC,
`challenge_inward_power_contact_scale_test.md`,
`c37470c668821521d011d4342b7e61c338a1ea38`; and inherited QLE,
`../2026-11-01-window/direct_quadratic_log_envelope_exact_constraint.md`,
`b2a9610e7469c25ea8962fbb8cd020fe338aaf1d`.
The exponential contact comparison is inherited; the quantitative
coercivity and the combined inequality below are the additional content.

## RCGC1. One source, with its literal even row

Let `u>0`, `F=-log u`, and suppose `F-P` has a global velocity maximum
at the classical source under consideration. Assume on all receivers

\[
 P(v\pm w)-P(v)\le\pm p\cdot w+b|w|^2,
 \qquad p=D_vP(v),\quad b>0.
                                                               \tag{RCGC1}
\]

The contact and positivity imply

\[
 \frac{u(v+w)+u(v-w)}{2u(v)}
                  \ge e^{-b|w|^2}\cosh(p\cdot w).
                                                               \tag{RCGC2}
\]

Write the actual row as `K(w)=k(w)|w|^(-d-sigma)`, with
`lambda<=k<=Lambda` and `k(w)=k(-w)`. Define the radial function

\[
 \mathcal H(a)=\int_{\mathbb R^d}e^{-|y|^2}
          [\cosh(a y_1)-1]|y|^{-d-\sigma}\,dy,
 \qquad a\ge0,
\]

and

\[
 c_- =\int(1-e^{-|y|^2})|y|^{-d-\sigma}\,dy<\infty.
\]

Both integrals are finite: near zero their numerators are quadratic,
and at infinity the first integrand is a shifted Gaussian times the
stable weight. Splitting the positive and negative parts in RCGC2
BEFORE inserting the coefficient bounds yields

\[
 \boxed{\quad
 \frac{L_Ku(v)}{u(v)}
   \ge b^{\sigma/2}
        \left[\lambda\mathcal H\!\left(\frac{|p|}{\sqrt b}\right)
                           -\Lambda c_-\right].
 \quad}                                                       \tag{RCGC3}
\]

The convention is `L_Ku=(1/2)int delta_w^2u K(w)dw`, as in JCR.
No row is differentiated, replaced by a common row, or assumed to
have source-receiver symmetry.

If `(T+L_K)u<=g`, this gives

\[
 T F\ge b^{\sigma/2}
       [\lambda\mathcal H(|p|/\sqrt b)-\Lambda c_-]-g/u.
                                                               \tag{RCGC4}
\]

One may replace the last term by `-g_+/u` for a one-sided bound.
All classical-domain, receiving-tail and essential-source repairs are
the native ones used in JCR/IWB; RCGC4 does not assert a new viscosity
or stochastic realization of the envelope.

## RCGC2. The actual size of the positive term

For constants depending only on `(d,sigma)`,

\[
 \mathcal H(a)\ge c a^2\quad(a\ge0),
 \qquad
 \mathcal H(a)\ge c a^{-d-\sigma}e^{a^2/4}\quad(a\ge4).
                                                               \tag{RCGC5}
\]

The first assertion follows from `cosh(a y_1)-1>=a^2y_1^2/2`.
For the second, integrate over `B((a/2)e_1,1/4)`. On this ball,

\[
 -|y|^2+a y_1=a^2/4-|y-(a/2)e_1|^2,
\]

the weight is bounded below by `c a^(-d-sigma)`, and
`cosh(a y_1)-1>=c exp(a y_1)`. The ball has fixed positive volume.
In particular a convenient weaker all-scale form is

\[
 \mathcal H(a)\ge c(e^{a^2/8}-1),\qquad a\ge0.
                                                               \tag{RCGC6}
\]

For a quadratic `P=b|v-c|^2`, put `s=b|v-c|^2`. Then
`|p|/sqrt b=2 sqrt s`, so the favorable term in RCGC3 is at least

\[
 c\lambda b^{\sigma/2}(e^{s/2}-1).
                                                               \tag{RCGC7}
\]

At large `s`, RCGC5 gives the sharper power-prefactored expression
`c lambda b^(sigma/2) exp(s) s^(-(d+sigma)/2)`.

## RCGC3. Combine it with the exact common-receiver gain

Use JCR's positive sum `Z=u_0(z_0)+u_1(z_1)`, `F=-log Z`, and a
quadratic pair velocity contact with common curvature bound `b`.
Write `p_i=D_(v_i)P`, `Delta=|v_0-v_1|>0`, and retain JCR's `S_R`.

There are two valid pair generators for the additive function Z:

1. independent single-coordinate jumps with the two original rows;
2. JCR's even common-receiver coupling plus its nonnegative residuals.

Both have exactly the original marginal generators, hence give the
SAME value of `L_pair Z`. Average their two lower bounds, rather than
claiming that either positive term was free in the other construction.
RCGC3 and JCR7 give

\[
 \begin{split}
 T_{\rm pair}F\ge{}&
  b^{\sigma/2}\left[
     c\lambda\sum_{i=0}^1\mathcal H(|p_i|/\sqrt b)-C\Lambda
                         \right]\\
 &+c\lambda\Delta^{-\sigma}
             \left(\frac{S_R}{2Z}-1\right)_+
       -\frac{(g_0+g_1)_+}{Z}.
 \end{split}                                                  \tag{RCGC8}
\]

Here `(T+L_i)u_i<=g_i` at the two sources. All constants in RCGC8
absorb the factor one half. This is a deterministic original-row
contact inequality, so it needs no new coupled martingale law.

If `P_v=b(|v_0-c_0|^2+|v_1-c_1|^2)` and `s=P_v`, then Jensen's
inequality applied to RCGC6 gives

\[
 \sum_i\mathcal H(|p_i|/\sqrt b)
                                  \ge c e^{s/4}-C.
                                                               \tag{RCGC9}
\]

Thus a large ACTUAL quadratic penalty carries its own exponential
native collision contribution, separately from the sharp spatial
common-receiver contribution.

## RCGC4. What it pays in the natural inward scaling

Set `p_*=1+sigma`, `theta=1/p_*`, and use IPC's normalized variables

\[
 q_0=v_0/R^\theta+Ae,\quad
 q_1=v_1/R^\theta-Ae,\quad
 s=B(|q_0|^2+|q_1|^2),\quad b=B R^{-2/p_*}.
\]

IPC2 at radial weight exponent zero gives the elementary absolute bound

\[
 |T_{\rm pair}P_v|
  \le C R^{-\sigma/p_*}
       \left[A^2\sqrt{Bs}+A s+B^{-1/2}s^{3/2}\right].
                                                               \tag{RCGC10}
\]

For `P_x=phi(R)`,

\[
 |T_{\rm pair}P_x|
   \le C R^{-\sigma/p_*}R|\phi'(R)|
                     (A+B^{-1/2}\sqrt s).
                                                               \tag{RCGC11}
\]

These formulas hold without already assuming correct inward placement.
At a legitimate interior contact, suppose the remaining positive time
derivative and source debit, multiplied by `R^(sigma/p_*)`, are bounded
by `J>=0`. Dropping the nonnegative common-receiver gain in RCGC8 and
using RCGC9--11 gives

\[
 e^{s/4}\le C K(1+s)^{3/2},
                                                               \tag{RCGC12}
\]

where one may take

\[
 \begin{split}
 K=1+{}&A^2B^{(1-\sigma)/2}+AB^{-\sigma/2}
             +B^{-(1+\sigma)/2}+J B^{-\sigma/2}\\
       &+R|\phi'(R)|
                   [AB^{-\sigma/2}+B^{-(1+\sigma)/2}].
 \end{split}
\]

The constants include the fixed ellipticity interval. Since
`(1+s)^(3/2)<=C exp(s/8)`, this proves the conditional displacement bound

\[
                          s\le C+8\log(CK).
                                                               \tag{RCGC13}
\]

Unlike an ordinary score-height placement estimate, RCGC13 depends on
the LOCAL transport and source coefficients. It does not depend directly
on the total global height debit of the comparison. Its premise is an
actual full contact with the stated source bound; it may not be applied
at an ordered spatial boundary with the wrong derivative inequality.

## RCGC5. The prefactor prevents an automatic closure

The positive term is multiplied by `B^(sigma/2)`. In the customary
placement `B` comparable to `(log A)/A^2`, that prefactor is

\[
 B^{\sigma/2}\asymp A^{-\sigma}(\log A)^{\sigma/2},
\]

while the first moving-center term has size
`A sqrt(log A) sqrt s`. Consequently exponential activation against that
term generally needs a penalty s of order `(1+sigma)log A` (with constants
and logarithmic corrections), rather than an order-one penalty. A
coupled-log anchor may have only `sigma log A` plus its spatial/barrier
debit. These scales must be checked before using RCGC13 to improve a
particular contact construction.

The estimate does not pay the ordered meeting face, supply a global
inward penalty, or dominate the intermediate spatial annulus by itself.
It gives an additional genuine native condition that an intermediate-
scale contact argument can retain. No complete target conclusion is
asserted.
