# Independent audit of the full-shift stable Bregman drop

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Verdict: **PASS for the stated auxiliary inequalities and current interface**.

Source read in full:

- `../notes/stable_bregman_shift_drop_and_full_mark_entropy_interface.md`,
  BSD v2, Git blob `77382dd366bbab325daa8a41653d4be9c10a3098`.

## 1. The coefficient-sensitive convexity constant

For Phi(p,Q)=Q^2 p^(gamma-2), the displayed Bregman formula is exact.
After division by the density ratio q, minimizing in q gives
gamma t^(2/gamma)-2t+2-gamma. Its second derivative is uniformly
positive for gamma in [1,gamma_0], gamma_0<2, and coefficient ratio
t in the compact structural interval. Restoring the powers gives
precisely p^(gamma-1)p'(C'-C)^2. At gamma=1 the formula is exact
without a limiting argument. Thus the coefficient control has no
inverse or vanishing gamma-1 factor.

Applying that Bregman bound relative to a probability average cancels
the affine term and gives bar p^gamma times the posterior variance.
The same estimate at a binary mean yields the harmonic density weight
p p'(p+p')^(gamma-2), with the displayed factor 2^(-gamma).

## 2. Small and arbitrary shifts

For |delta|<=a^(1/sigma), the stable relative score estimate bounds
both the likelihood ratio and its deviation from one. The resulting
conditional covariance formula for C_a(x+delta)-C_a(x) is correct.
Cauchy--Schwarz pays its square by the conditional variance times
|delta|^2/a^(2/sigma). The two output densities are comparable in
this range, so even their sum of gamma powers is paid. Integrating
the conditional Jensen gap gives exactly V(a/2)-V(a).

For b=|delta|^sigma, the stable shift ratio is uniformly bounded.
The explicit remainder in BSD7 is therefore a nonnegative probability
kernel for one structural theta. Its identity

    P_b=theta P_b B_delta+(1-theta)S_delta

is literal, despite the occurrence of P_b on both sides. Jensen
across that positive mixture and then within its components gives
V(z)-V(P_bz)>=theta[V(z)-V(B_delta z)]. Combining this with the binary
gap proves BSD6 for every shift. No comparison of different latent
coefficients or shifted physical states is used.

The arbitrary-shift conclusion requires the harmonic weight. The
source correctly avoids extending the stronger comparable-density
weight to arbitrary density ratios. It also keeps the needed
large-amplitude endpoint a+|delta|^sigma.

## 3. Exact current and the full mark integral

For large density ratio the positive coefficient lower bound gives
the favorable density form directly. On the bounded ratio region,
Young's inequality leaves p^2 Delta(p^(gamma-1))/Delta p, which is
bounded by C(gamma-1)p^gamma and therefore by the harmonic weight
times C(gamma-1). This verifies BSD9 and its uniformity near gamma=1.
The factor gamma m/4 in BSD10 agrees with the exact paired forward
entropy identity.

Both radial integrals in BSD11 are finite without cutoffs. The small
one contributes C h^sigma/a because sigma<2, and the large one
contributes the same scale because sigma>0. Thus BSD12 is correct.
The amplitude derivative in BSD13 is the full nonnegative paired
Bregman form; its auxiliary shift remains distinct from the physical
mark indexing the numerator. Jensen monotonicity also supplies the
integrated statement when no pointwise derivative is used.

## 4. Parameter and chronology scope

Using ORIGINAL q_w in the numerator while reserving q_w-kappa for
coercivity is the correct v2 convention. Subtracting a constant does
not change the output coefficient increment, and the original
numerator is independent of the auxiliary kappa variation. The
stable reference derivative is exactly the removed constant core.

The result pays the previously unpaid output-shift diagonal by
explicit, mark-dependent amplitude drops. It does not by itself
integrate those drops across changing physical ages. In particular
the latent projected measure at age h is the law of X_s+hV_s;
changing h is not a common convolution of a fixed measure. The
source retains this separate PSK obligation and makes no projected
Krylov or native signed-current closure claim.

No correction is required at the stated scope.

