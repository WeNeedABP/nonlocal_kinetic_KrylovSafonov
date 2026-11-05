# Independent audit of the higher-copy Hilbert circulation obstruction

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas/audit_cantor`.

## 1. Frozen source and review provenance

The complete candidate `many_copy_hilbert_circulation_obstruction_20261025c.md`
was read and independently reconstructed, with frozen identity

```text
bytes: 12719
SHA-256: 645b350e960c6bcfb637e13f10abdc3077b4ef41ad002c48fc320017476440df
Git blob SHA-1: 5c061e2b1d4f372eb1e96f39de70d4cf1f714e6f
```

The complete load-bearing definition source was also read:

```text
mass_hilbert_spread_primitive_20261025b.md (MHP)
SHA-256: 19756e970e1829f3e7d2b545ddd6c8933fc036a978ee8bfea47a62df01a2d976
Git blob SHA-1: 8ac3550ee19799310b5ffb92ccb63ef973ebe776
```

The exact certificate and saved output were read and checked:

```text
check_hilbert_circulation_coefficient_20261025c.py
SHA-256: eebe14256b0a5aa24043132c080dabfd730cf3545370184200f8a870610fb718
Git blob SHA-1: 947de52062ec99e9946c987efdd3fd8871ef60a0

hilbert_circulation_exact_output_20261025c.json
SHA-256: d209eb2f64f1fd070a68d8d660bcb4566680fbceb39bac2fe7c319115988c0df
Git blob SHA-1: 54fc263025416f0c1c64c9705b1c6f438062f765
```

The script was imported with its main block disabled and bytecode writing
disabled; its `check(2)` and `check(3)` results were recomputed without
rewriting the saved output. Both exactly match that output. An independent
exact polynomial expansion also verified MCO2.3 and the symbolic identity
in MCO2.4 after factoring `3k(S_q-S_p)`. The all-`k` argument below is the
proof; the finite certificate is only a supplementary check.

For interpretation of the final correction claim, the complete MMP note
was read at SHA-256
`b508769ef22c1fa49a888b680b28de8d940c2283b05711a675bdd4a3a57cc320`
(Git blob `8187c23ef4ac8172e937399d5db2554819ee80b0`). The HSR context
was read at SHA-256
`660cda019d307c64315e782a2f3ca080e534639225cf3d9184ae759ec6565797`.
Prior-audit search excerpts and source status lines were not used as
evidence of mathematical correctness. MHP's collision theorem and SNT's
separate theorem are not recertified here.

No agents were spawned. No source, certificate, output, or checkpoint was
edited. This audit is the only file written by this review.

## 2. Verdict and exact scope

**Verdict: NO SUBSTANTIVE GAP FOUND in MCO1--MCO4, with one harmless
periodic-Hilbert wording correction recorded in Section 10.**

For each fixed integer `k>=2` and fixed `1<sigma<2`, the construction
produces smooth, strictly positive velocity posterior densities on the
periodic mass-label domain with instantaneous mass `m=1` and mean `b=0`.
The actual physical free-transport derivative of the periodic, regularized
MHP primitive at these data can have either sign and can be made unbounded
in either direction. The regularizer is fixed at one. A fixed positive
Gaussian width can be retained while frequency increases, so all fixed
velocity moments and continuous smooth local posterior functionals on
that fixed mixture family stay bounded.

This is an instantaneous functional counterexample to a universal nonlinear
transport sign, in the explicitly periodic setting. It does not establish
that these profiles are reached at a positive time by an actual stable-like
law, make a physical-time integrated quantity unbounded, resolve real-line
mass-label endpoint terms, or refute occupation overlap or the target
Holder theorem. No constant or parameter choice is asserted uniform in `k`.

## 3. Exact primitive and exact transport tangent

At the indicated instant, the mass-coordinate transport law is

```text
pi_tau=-partial_a[m(v-b)pi]=-v partial_a pi.
```

For atomic posteriors this is exactly `(p_i)_tau=-v_i(p_i)_a`.
Although the spatial profiles have zero mean at that instant, their
transport tangent need not have zero first velocity moment. The source
explicitly allows the subsequent mean and mass profiles to change. Thus
there is no illegitimate projection of the tangent back onto the centered
family. These data can also be realized directly as the initial density
of smooth free transport on a spatial circle.

For group `I`, symmetrizing the distinguished `J` factor in MHP gives the
Gaussian integrand `(s_I/k-z) exp(-t sum_all(v-z)^2)`. If
`s=s_I+s_J`, Gaussian-center integration yields

```text
integral (s_I/k-z) exp(-t sum_all(v-z)^2) dz
 =sqrt(pi/(Nt)) [(s_I-s_J)/N] exp(-t R_(I,J)^2).
```

Multiplication by MHP's scale weight and integration in `t` with the
regularizer one therefore gives exactly the positive factor

```text
sqrt(pi/N) Gamma(1-sigma/2)
```

times the polynomial functional in MCO1.2. There is no missing sign or
factor from the Gaussian-center integration.

The kernel matrix `G` is antisymmetric because swapping groups reverses
`s_I-s_J` and preserves the spread. Since `H` is skew-adjoint, the
operator `G H` on vector-valued spatial functions is self-adjoint. Hence
`P_tau=2<q_tau,G Hq>`. Differentiating the product law gives precisely
the slotwise expression in MCO1.3. Replacing it by advection at an averaged
group velocity would be incorrect and is not done in this candidate.

## 4. Loop coefficient before the small-velocity expansion

Let `h_i(theta)=mu_i cos(theta)+nu_i sin(theta)`. Direct averaging gives

```text
average h_i' = 0,
average h_i' h_j = -(mu_i nu_j-nu_i mu_j)/2.
```

Consequently, for two slots, the quadratic coefficient of the averaged
transport is

```text
c_(i,j)=(v_i-v_j)(mu_i nu_j-nu_i mu_j)/2.
```

For `k` slots, select the differentiated slot and the one further slot
supplying the second loop factor. Grouping the two possible differentiated
slots produces the same expression for each unordered pair, with `p`
in the remaining `k-2` slots. This proves the claimed sum over
`binom(k,2)` pairs. All higher terms form a finite polynomial in the
amplitude; the uniform `O(z^3)` bound is valid (odd averaged powers in
fact vanish).

The stated five-velocity probabilities and signed directions have zero
first moment; the directions also have zero mass. Their variances and
fourth moments give exactly

```text
S_p=2, S_q=1,
mu_2=2, mu_4=2, nu_2=8, nu_4=32,
mu_4 nu_2-mu_2 nu_4=-48.
```

For a fixed slot pair, the two terms in the antisymmetric direction factor
give equal contributions after swapping the distinguished variables.
Thus their factor `1/2` cancels, leaving the pairing of

```text
(v-w)(v+w+D)/N * (1+R_N^2)^gamma
```

against `mu(v)nu(w)` and the other independent samples. The matrix kernel
is symmetric within each group, so every slot pair contributes equally.

## 5. All-k Taylor calculation, including lower-order cancellations

Use dimensionless distinguished variables `v,w`, and set

```text
B=1/N, A=1-B,
E=A(v^2+w^2)-2Bvw,
L=-2BS(v+w),
C=sum_(other slots) u_i^2-BS^2.
```

Then the actual spread is `eta^2(E+L+C)` and the two prefactors supply
an overall factor `eta^2`.

The polynomial paired against the two even signed directions is
antisymmetric under `v<->w`. A surviving monomial must have both
individual exponents even and at least two, because of the zero mass and
vanishing odd moments of the directions. These facts account for all
the lower-order cancellations:

- At Taylor orders zero and one, the total degree is at most four.
  The only possible surviving degree-four monomial is `v^2 w^2`, whose
  coefficient vanishes by antisymmetry.
- At order two, the only possibly nonzero surviving terms are the
  degree-six pair `v^4 w^2-v^2 w^4`. They come from
  `(v^2-w^2)E^2`, so their coefficient is independent of the frozen
  samples. It cancels between the right `q` and right `p` product laws.
- At order three, degree-eight surviving terms are likewise independent
  of the frozen samples and cancel. The only remaining possible
  contribution has degree six; degree four again vanishes by
  antisymmetry, and odd individual powers vanish on integration.

The degree-six contribution at order three is exactly

```text
(v^2-w^2)[3E^2 C+3E L^2] + D(v-w)3E^2 L.
```

Its `v^4 w^2` coefficient is

```text
3(A^2+4B^2)C
 +12B^2(A-4B)S^2
 -6B(A^2+4B^2)DS,
```

and its `v^2 w^4` coefficient is the negative. This verifies MCO2.3;
the phrase concerning the coefficient difference should be understood
as the coefficient of the antisymmetric monomial pair, not as an extra
factor of two.

For the independent centered frozen samples,

```text
E S^2=(k-2)S_p+k S_receiver,
E C=A E S^2,
E DS=(k-2)S_p-k S_receiver.
```

Taking the difference between right receivers `q` and `p` produces

```text
3k(S_q-S_p)
 [(A+2B)(A^2+4B^2)+4B^2(A-4B)]
 =3k(S_q-S_p)(1-B+7B^2-15B^3).
```

This is an identity for every `k`, using only `B=1/(2k)` at the final
normalization step. Pairing the antisymmetric monomials contributes
`mu_4 nu_2-mu_2 nu_4`; the prefactor `1/N` turns `3k` into `3/2`.
Multiplication by `binom(gamma,3)` and by the slot-pair multiplicity
therefore proves the exact leading coefficient MCO2.5.

Since `gamma=(sigma-2)/2` is in `(-1/2,0)`, its cubic binomial coefficient
is negative. For `0<B<=1/4`, the remaining polynomial is at least
`1-B-15B^3>=33/64`. Together with the two negative numerical factors
`S_q-S_p=-1` and the moment determinant `-48`, this proves `L_k<0`.
Reversing `nu` reverses the circulation coefficient.

The finite certificate returned raw coefficients `(0,0,0,549/8)` for
`k=2` and `(0,0,0,69)` for `k=3`, exactly as saved. These checks are
consistent with, but do not replace, the degree argument and all-k identity.

## 6. Uniform small-velocity and small-amplitude remainders

All actual atomic velocities are bounded by `2eta`, so
`0<=R_N^2<=4N eta^2`. For fixed `k,sigma`, choose
`4N eta^2<=1/2`. The fourth derivative of `(1+x)^gamma` is bounded on
`[0,1/2]`; thus the error after its cubic expansion is bounded by
`C_gamma(4N eta^2)^4`. The velocity prefactors are `O_k(eta^2)`, and
all remaining measures have finite, fixed total variation. Therefore
the full circulation remainder is `O_(k,sigma)(eta^10)`, as claimed.
The nonzero order-eight coefficient dominates for sufficiently small
positive `eta`; this assertion is for each fixed `k`, not uniformly in it.

After choosing `eta` and the loop orientation, fix an amplitude interval
small enough to keep every component weight strictly positive. The averaged
loop is a finite polynomial, uniformly on that interval. Hence

```text
integral Fbar(z chi(y))^T G Delta dy
 =z^2 C_k(eta) integral chi(y)^2 dy+O(z^3).
```

All constants here are independent of the later spatial scale `delta`.
Choosing `z` sufficiently small after `eta` makes this expression positive.
The leading coefficient may be very small; the subsequent construction is
allowed to choose a correspondingly small `delta`. No quantitative lower
bound uniform in `eta`, `k`, or `sigma` is claimed.

## 7. Logarithmic background, localization, and every fast error

A background with the stated geometry exists: on a fixed coordinate arc
around zero, keep the `q` plateau to the left of `-delta/4`, transition
to `p` within a comparably small interval, and keep the `p` plateau through
`(delta,2delta)`. Close the periodic profile with a fixed smooth transition
away from zero. All weights remain in a fixed compact positive part of the
simplex. The transition near zero can be chosen, for example, within
`[-delta/4,delta/4]`, so it is uniformly separated from the loop support
by a distance comparable to `delta`.

For `a=delta y`, `1<=y<=2`, integrate the constant difference
`Delta=q^tensor k-p^tensor k` over the fixed left plateau. Since

```text
cot((a-c)/2)/(2pi)=1/[pi(a-c)]+O(|a-c|)
```

near zero, this contributes `Delta log(1/delta)/pi+O(1)`. The near
transition has length `O(delta)` and distance at least a constant times
`delta`, so its contribution is `O(1)`. The rest is separated from the
evaluation arc and is uniformly bounded. The periodic transform of the
constant `p^tensor k` is zero. This proves MCO3.1 with its stated positive
sign and with a uniform bounded remainder.

On the loop support the background is exactly `p`. Differentiating the
amplitude and the phase separately gives exactly

```text
q_tau=(q0)_tau+L F(z chi(a/delta),La)+E_(delta,L).
```

For fixed parameters `k,eta,z`, all finite group coefficients are bounded.
The fast term and the group perturbation have support of length `delta`,
so both have `L2` norms at most `C sqrt(delta)`, uniformly in `L,delta`.
The periodic Hilbert transform has operator norm at most one on `L2`.
Therefore the entire fast self-interaction obeys

```text
|2L<F,G HZ>|<=C L delta.
```

This estimate includes the nonzero averages and higher harmonics created
by the nonlinear group products. They have not been assigned a favorable
sign or discarded.

For completeness, the slow errors can be bounded more explicitly than
the candidate requires. The cutoff derivative has size `O(1/delta)`
on a set of length `delta`, so
`||E_(delta,L)||_2<=C delta^(-1/2)`, uniformly in `L`. A fixed rescaled
background transition similarly gives
`||(q0)_tau||_2<=C(1+delta^(-1/2))`. Also `||q||_2<=C` uniformly.
Consequently all terms with `(q0)_tau` or `E_(delta,L)` have total
absolute value at most `C(1+delta^(-1/2))`. Dividing by `L delta`
makes them vanish when `L` tends to infinity at fixed `delta`.

For that fixed `delta`, the fast expression has finitely many smooth
angular harmonics. Ordinary periodic averaging on the fixed support
therefore gives exactly the limit displayed before MCO3.5. Inserting
the Hilbert-background expansion shows that its normalized contribution is

```text
(2/pi) [integral Fbar(z chi(y))^T G Delta dy] log(1/delta)+O(1),
```

with the `O(1)` independent of `delta`. The self-interaction contributes
at most another fixed constant to the normalized expression. The slow
errors disappear in the fixed-`delta` frequency limit. This proves
MCO3.6, with a strictly positive logarithmic coefficient.

Choose `delta` to make that coefficient dominate all fixed bounded errors,
then take arbitrarily large integer `L`. The derivative is eventually
bounded below by a positive multiple of `L delta`, hence tends to positive
infinity. Replacing `nu` by `-nu` reverses the averaged loop exactly:
the new loop traverses the old loop in the opposite angular direction.
The same absolute self-error estimates hold, so the corresponding limsup
is negative and gives unbounded negative derivatives. No exchange of the
nonuniform `delta` and `L` limits is used.

## 8. Gaussian smoothing with one width fixed along the sequence

Let `phi_s` be a centered Gaussian of positive width `s`, and replace each
atom by `phi_s(v-v_i)`. The component-weight profiles remain strictly
positive and sum to one, so the posterior density is smooth and strictly
positive for every velocity. Its conditional mean remains exactly zero.

The transport tangent after smoothing must use the actual velocity
`-v partial_a pi`, not the component mean `-v_i partial_a pi`. The
candidate's dominated-convergence and fixed-width claims are valid with
this actual tangent. To see it explicitly, expand each product posterior
in its finite component labels. The primitive coefficients are expectations
of `G` under independent component Gaussians. The derivative coefficients
are expectations of `v_ell G` for the differentiated slot. These are fixed
finite matrices/tensors for each `s`, and they converge to the atomic
coefficients as `s` tends to zero.

Because `gamma<0`, `|G|` is bounded by a constant times the sum of the
absolute sampled velocities. Thus `|v_ell G|` has at most quadratic
growth. Coupling samples as `v_i+s Z_i` for `s` in a fixed bounded interval
supplies a common integrable Gaussian-moment bound. This proves the required
coefficient convergence and the finite-profile derivative convergence.

In particular, the smoothed loop-background circulation converges to its
nonzero atomic value. Choose one sufficiently small positive `s` to preserve
that value and the sign of the amplitude-averaged coefficient. Then keep
`s` fixed. The spatial expansion still has only finitely many component
labels and bounded coefficient tensors; all of Section 7 applies directly
with constants depending on this fixed width. Choosing `delta` and then
letting `L` increase therefore proves the smooth unbounded-sign assertion
without sending the Gaussian width to zero along the frequency sequence.

The weights range over a fixed compact set and the Gaussian components are
fixed, so every fixed velocity moment is uniformly bounded. Smooth local
posterior functionals continuous on this compact mixture family are bounded
as well. Inverse spread moments require their usual sample-number/exponent
condition; when finite, a fixed dominating Gaussian mixture gives a uniform
bound over the component weights. Nothing here claims finite inverse spread
moments for the atomic approximants or for exponents at their divergence
threshold.

## 9. Local entropy and mass-mean corrections

On the fixed Gaussian-mixture family, the differential of a fixed smooth
local posterior functional, evaluated on each of the finitely many directions
`v phi_s(v-v_i)`, is uniformly bounded. Its fast transport derivative is
therefore at most `C L delta` in absolute value; background and cutoff
derivatives contribute an `L`-independent term for fixed `delta`. The
constant multiplying `L delta` is independent of `delta`, because the
underlying velocity-law family is fixed. Hence it cannot dominate the
oriented `L delta log(1/delta)` term for every choice of profile.

For any fixed nonzero scalar multiplying `P`, orient the loop to make its
logarithmic contribution positive, then choose `delta` sufficiently small.
This proves the stated failure of correction by any one such fixed local
entropy in the smooth differentiable scope. It is not a theorem about all
nonlocal centered-shape corrections or nonsmooth functionals.

The mass-momentum example is also accurate. Its functional is
`<b,H log(1+q)>`, where here `b=0` and `q=1/m=1` are spatially constant.
Both terms of its first differential vanish: `H` kills the constant, and
the other term contains `b=0`. Its derivative is zero despite the generally
nonzero subsequent mean tangent. The broader statement in MCO4 explicitly
requires this vanishing first differential; it does not claim that every
mass/mean functional has zero derivative.

## 10. Issues and limits

1. **Minor wording correction:** on the circle, `H` is an `L2` contraction
   and an isometry only on the mean-zero subspace. MCO3 calls it an
   isometry, although the nonlinear `Z` can have a constant component.
   The displayed estimate uses only `||HZ||_2<=||Z||_2`, so changing the
   word to “contraction” repairs the wording without changing any bound.
2. **Preserve the actual tangent under smoothing.** Component means cannot
   replace sampled velocities in the differentiated Gaussian-mixture
   formula. Section 8 reconstructs the valid interpretation of the source's
   smoothing passage; no extra premise is needed.
3. **Retain the order and dependence of choices.** `k,sigma`, then `eta`,
   orientation and amplitude, a fixed Gaussian width if desired, `delta`,
   and finally large `L` are chosen in that order. Neither the small-velocity
   sign nor the required logarithmic scale is claimed quantitatively
   uniform over all sample numbers.
4. **Retain the instantaneous periodic scope.** The result does not remove
   real-line endpoint obligations or establish temporal, collision, or
   actual-positive-time-law obstructions. “All fixed smooth zeroth-order
   posterior functionals” refers to smooth functions of the velocity law
   on the fixed compact mixture family, not arbitrary functionals involving
   unbounded spatial derivatives.

With these interpretations, the general-k Taylor coefficient, all spatial
error estimates, sign reversal, fixed-width smoothing, and stated local
correction obstruction are rigorous. No source edit was made by this audit.

## 11. Narrow periodic-Hilbert wording repair recheck

Date: 2026-10-25. After the independent audit was completed, the author
reported replacing “H's L2 isometry gives” by “H's L2 contraction gives”.
The actual revised local bytes were checked. There is exactly one instance
of the repaired phrase, and reversing only that replacement reproduces the
original frozen SHA-256 in Section 1 exactly. Thus this is a verified
one-phrase change, with no theorem, estimate, or proof alteration.

The repaired source has identity

```text
bytes: 12722
SHA-256: 1752294c11b3be0f0735cb5976a516370794570efbcd77e29d7d03b089396941
Git blob SHA-1: fefcced14b1f3dfcd4fbfb9c0f3c467f82859b0b
```

This resolves Section 10's sole wording correction. The detailed
reconstruction and all scope limitations are unchanged.

**Recheck verdict: NO GAP FOUND for the stated instantaneous periodic
obstruction at the repaired source hash above.** Only this appendix was
written during the recheck; no candidate or checkpoint was edited.
