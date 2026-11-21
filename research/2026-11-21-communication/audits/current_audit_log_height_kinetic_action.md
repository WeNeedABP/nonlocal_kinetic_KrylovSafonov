# Independent audit of LKA36

Date: 2026-11-21 UTC. Reviewer: `/root/contact_current`.
Verdict: **NO_GAP_FOUND** in the stated classical true-contact theorem
for `1<sigma<2`, its matched gradient debit, and its moving finite-level
geometric comparison. No communication theorem is certified.

Frozen source:
`notes/particle_log_height_kinetic_action_and_matched_contact_debit.md`,
Git blob `3c68aa2f3b1c8b271671e6c2d0f4f05044bb4c5e`.
The reviewer did not develop the action or the logarithmic-height
matching. The reviewer independently checked WTA36 earlier and here
reconstructed the new action, comparison and matching calculations.

## 1. Directed action and transport sign

The endpoint conditions for a path starting at (x,v) and ending at zero
are indeed `int u=-v` and `int s u=x`: substituting the first into
`0=x+h v+int(h-s)u` proves the second. With the multipliers used in K2,
`xi.x+eta.v=int(s xi-eta).u`. The Legendre transform of the stated
L_gamma is `gamma |p|^sigma/sigma`, giving exactly K2, including its
sign and coefficient.

At its optimizing covector, differentiation gives

    v=gamma int_0^h |eta-s xi|^(sigma-2)(eta-s xi)ds,
    partial_h C_h=-(gamma/sigma)|eta-h xi|^sigma.

Taking the scalar product of the first identity with xi and integrating
the derivative of `|eta-s xi|^sigma` gives the displayed formula for
`v.xi`. Consequently

    partial_h C_h-v.grad_x C_h
                         =-(gamma/sigma)|grad_v C_h|^sigma.

Under h=T-t and simultaneous free transport of the two physical points,
the derivative is therefore POSITIVE, as in K4. Reversing the control
action would change this sign; no such reversal occurs in the source.

The C2 assertion is also valid. The dual Hessian has positive quadratic
form obtained by integrating `|delta eta-s delta xi|^2` with the positive
sigma-Hessian weight. On a normalized nonzero covector sphere this is
uniformly coercive. Its upper bound near a zero of `eta-s xi` follows
from integrability of `|s-s_0|^(sigma-2)`; near such a zero xi is bounded
away from zero. This also gives continuity by uniform integrability.
Legendre inversion yields C2 regularity of C_h away from zero. Its
beta-homogeneity, with beta>2, extends the Hessian continuously as zero
at the origin.

## 2. Scaling and contact displacement

The energy identity gives
`||u||_Lbeta=beta^(1/beta)gamma^(1/sigma)C_h^(1/beta)`.
Hölder applied to `int u` and `int s u` yields K5 with the respective
powers `h^(1/sigma)` and `h^(1+1/sigma)`. The change
`u(s)=h^(1/sigma-1)U(s/h)` makes its total beta-energy independent of h,
which verifies K6. The gamma factor is
`gamma^(-1/(sigma-1))`, not a different dual normalization.

No stable generator of this superquadratic action is invoked. Its
large-mark growth therefore creates no omitted tail integral.

## 3. Actual synchronous receivers and lower tests

At a genuine minimizer, K9 follows directly from the nonnegative action.
The competitor `a+(0,w)` for `z+(0,w)` leaves their relative state
unchanged. Exponentiating the infimum comparison consequently proves
K10 at EVERY original physical mark. Its paired integral uses the same
row at the original contact a. No receiving row at a shifted phase is
substituted.

The free-transport competitor in time and the directed identity K4 give
K11. At a differentiability point, the two attained-infimum inequalities
give equality with that active branch. At a smooth lower test, an active
branch is a touching upper test, so the first derivatives agree there.
In particular

    grad_z R=-grad_d C_h,
    grad_z H=exp(q) grad_a F

at such a contact. The latter identity is also obtained from stationarity
in a. Together with the lower and upper quadratic local bounds it makes
the paired small-mark remainder legitimate at the product contacts used
later. The full tail is paid by the actual F receiving integrability and
K10. Thus the exact upper source is K12.

If a bounded smooth minorant is used for construction, its value and
derivatives must agree with the original at the chosen contact. The
original receivers are larger, so the same comparison has the required
favorable direction. The source correctly leaves contact legality as an
obligation rather than inferring it from a global auxiliary extension.

## 4. The WTA powers match exactly

With `U=exp(R)=1+epsilon H`, WTA gives

    b_H=epsilon kappa(U),
    b_R=(U/epsilon)b_H=U kappa(U),
    p U^p<=b_R<=p 2^(1-1/p)U^p.

The phase maximum of the positive product supplies
`zeta=b_H grad_v H=b_R grad_v R`. The logarithmic-height action term
in the product inequality is therefore exactly

    (gamma/sigma)b_R^(1-sigma)|zeta|^sigma.

Because sigma>1, the exponent 1-sigma is NEGATIVE: the LOWER hazard
bound is the one giving its upper bound
`(gamma/sigma)p^(1-sigma)U^(p(1-sigma))|zeta|^sigma`.
This agrees with the WTA positive affine power and justifies the fixed
gamma choice in K18. There is no missing epsilon factor.

For the remaining source, `exp(q)<=U` and
`b_H U=epsilon b_R` give precisely the negative term
`-epsilon A b_R`. WNC's nonaffine cost has the unchanged power
`U^(p(1-sigma/r))`. Thus K16--K19 have the stated signs, coefficients
and height powers. The row is the same full original even row selected
at the genuine contact throughout this calculation.

## 5. Maximum convention and native geometry

At a smooth interior spacetime maximum of the weighted product, its
material derivative is the displayed time weight derivative, while its
full velocity jump generator is nonpositive because the phase maximum
is global for those receivers. For an attained differentiable maximum
value at a time, the corresponding inequality has the lower derivative
orientation stated in the source. Neither assertion is used at an
arbitrary one-sided terminal maximum.

For H_i<=M, the original minimizer has F_i<=M and action at most
`log(1+epsilon M)`. In the kinetic metric the position contribution to
K5 has exponent `1/(1+sigma)`, so both displacement terms have the same
power `h^(1/sigma)`. This verifies every exponent in K20. Taking
`M=kappa log(1/h)` leaves only powers of `log log(1/h)` in the action
error. If `C_1 kappa<1/sigma`, that error is eventually smaller than
the retained native gap. The native stage is taken after each fixed
h, level and compact, as explicitly required; no uniform all-stage
contact legality is asserted.

## 6. Remaining scope

The matching uses the maximizing relation. It does not bound the positive
gradient source in K12 on an ordinary source occupation, and therefore
does not construct a new HSP optional-height law. The observer's exact
material derivative remains in K19. In particular the hard-cap copy
clock has not disappeared, and the theorem does not supply a two-colour
maximum principle or a spatial communication contradiction. These
unresolved interfaces are correctly stated in the frozen source.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
