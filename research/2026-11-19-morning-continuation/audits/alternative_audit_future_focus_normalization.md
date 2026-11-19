# Independent audit of the future-focus normalization ledger

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.
Target: FAN32, `notes/receiving_future_focus_normalization_ledger.md`.
Frozen target blob: `d35eba7d6717aad0fd4777f29a44164e2650a58b`.
Result: **NO_GAP_FOUND** in the geometric age lemma and scoped diagnostics.

The complete target was read. ASP32 at
`1211c856d499960e5451894792acd9ef0f87d464`, SER32 v1.1 at
`ac9c1cc7ec2967fccf3eeb8ec680136c2337a38f`, and LRS32 at
`83d0d9c242c1f88cb2d42d2ff8632b2f689086c8` were also read in full.
This audit verifies FAN1 as an explicit input and does not independently
recertify the older VSI theorem cited as its possible source.

## 1. Homogeneity and the normalized-age bound

For a nontrivial pair, D is positive. The relation
`p^N+q^N=1` and the triangle inequality give exactly
`|xi|/D^k<=A^(-k)q^k+a p`. Raising to the subunit power alpha/k
and applying the two assumed seminorm bounds produces FAN4 with
the stated constants. All variables scale with their stated kinetic
weights, so the denominator is homogeneous of degree alpha.

The quotient is bounded over all nonnegative ages because
`beta>alpha/k`. Its supremum is at least the velocity seminorm by
using age zero and the stated velocity-only approximating pairs.
Neither conclusion assumes attainment of that supremum.

For `r=alpha/k<=beta<1`, differentiation of
`((1+x)^beta-1)/x^r` has precisely the sign in FAN7. Replacing r
by beta in its subtracted positive term gives the nonnegative
lower bound `beta[1-(1+x)^(beta-1)]`. Thus the function is
nondecreasing on x>=1. FAN5 then contradicts every quotient at
least M with `a>=epsilon`. This proves FAN6, including its strict
inequality and its failure to give a positive lower bound on age.

## 2. Fixed-focus barrier calculation

At the fixed focus, the relative free-flight derivative of
`xi+(a0-t)zeta` is zero. The stated derivative of the normalized
majorant therefore comes only from its explicit age factor and has
the favorable negative sign in FAN8. Replacing d by a nondecreasing
smooth majorant constant near zero keeps this identity. Its radial
monotonicity follows from `alpha-sigma beta>0`, so the replacement
is indeed a majorant and agrees with the unit-radius anchor value.

For the claimed fixed structural flattening, log derivatives of this
radial function have size O(alpha): write its logarithm as
`alpha log psi(d)+beta log(1+tau/(epsilon psi(d)^sigma))` minus
the constant normalization. The derivatives of the age ratio are
uniformly bounded when `tau/epsilon<=1` and psi has a fixed positive
floor. In the scaled spatial variable, the velocity jump direction
has bounded coefficient `A^k tau`. The second velocity derivatives
and full paired stable action are consequently O(alpha), using the
same near/far split as the smoothed power barrier and `alpha<sigma`
for its complete far tail. N=8 gives N/k>2, as needed for the
displayed spatial power through second directional derivatives.

These calculations are conditional on the exact majorant premise
stated in Section 3. They do not supply that sharp modulus or a
positive strip. The physical gap can remain of order a0 even when
the focused gap vanishes, so the separate narrow-cone warning is real.

## 3. Cutoffs and entrance debit

The bounded normalized-age family admits a fixed-focus comparison
of radius rho exactly when `T_*-t<=H rho^sigma`; hence FAN9 is
the correct coarse cutoff. Boundary selection at normalized age H
does not give a sharper comparison below radius one at the initial
time. The stated slack condition supplies only the claimed coarse
range, with small-radius majorization left separate.

At the same-position unit-velocity pair, direct expansion gives the
linear term `beta h/epsilon` in FAN10; the spatial anisotropy term
has order `h^(N/k)>h^2` at the fixed parameters. Dividing the
normalized entrance correction by an actual cohort of mass
proportional to eta h therefore retains the factor `1/(eta epsilon)`.

Finally the aligned material derivative in FAN11 follows by direct
differentiation of the anisotropic power at unit radius. Substitution
of ASP's upper spatial-fraction certificate yields the stated
positive A exponent. The target correctly calls this a comparison
of sufficient certificates, not a lower bound on actual contact
occupation or a universal impossibility theorem.

The remaining normalization and original-source chronology gates
are stated honestly. No unrestricted target conclusion is certified.
