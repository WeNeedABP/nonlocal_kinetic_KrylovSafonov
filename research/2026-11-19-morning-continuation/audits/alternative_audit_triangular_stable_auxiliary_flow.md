# Independent audit of the triangular stable auxiliary flow

Date: 2026-11-19 UTC. Auditor: `/root/alternative`.
Frozen source: TAF32 version 1,
`../notes/receiving_triangular_stable_auxiliary_flow.md`, Git blob
`88b7ad126f2be716c60122ff614419979e816454`.
Verdict: **NO_GAP_FOUND in the stated auxiliary and conditional scope.**
This is a written mathematical review, not formal verification or a target
regularity result. The same-mark coefficient energy remains an obligation.

## Reconstruction of the observer and the commutator

I read the complete frozen note and independently reconstructed the
operator signs before seeing its completed scalar estimate. I also read
TSA version 2, blob `8fb435cafe4fab800edaa3892540d08d269b0fa7`, and its
matching root audit, blob `e2805bf40243f52b66501e954071cd695fdbf228`.
Both historical files are materialized byte-exact in the local checkout.
TAF32 correctly credits the prior positive physical/auxiliary construction.

For `B=v.grad_x`, direct differentiation of the symmetric second difference
gives `[B,L_u]=-partial_u L_u`. All constant convolution generators
commute. Consequently the commutator with the exponential of the integrated
generator is its generator commutator times the same convolution. Integration
by parts against `(1+u/h)^m` yields a negative `a L_0` and the positive
`(am/h)int_(−h)^0(1+u/h)^(m−1)L_u du`, exactly TAF9. The u=−h boundary
vanishes; the u=0 boundary has the stated sign. Fourier testing gives the
same sign independently. The absolute-continuity argument across a zero
of `eta+u xi` is valid for every `sigma>0`.

Differentiation in h, with the underlying latent pair fixed, gives TAF4.
The moving left boundary again vanishes, including m=1. Its measure is
nonnegative. Subtracting that derivative measure from the positive
commutator measure gives `(m/h)M_h` exactly. This is equality of genuine
Levy measures, not merely coercivity of their symbols. The observer has
ordinary convolution age ordering and a smooth density at positive ages;
the latter follows from the stated frequency lower bound and Fourier
integrability of every polynomial times its characteristic function.

## Exact entropy balance and scalar constant

For a smooth pair with finite displayed integrals, symmetric integration by
parts gives `partial_h int Phi(Z_h)=-D_(A_h)[Z_h]`, with precisely the
one-half convention in TAF13. Linearity in the Levy measure gives TAF15.
Combining the physical common-row equation with the commutator then gives
TAF20. This requires the actual original pair equation TAF16; it cannot
be asserted for an instantaneous row feature `q=k_(w0)p` without its extra
source. TAF32 expressly retains this restriction.

For the scalar current, put r and s for the endpoint densities and b,c for
their coefficients. When r>=s,

    br-cs=b(r-s)+s(b-c).

The density coefficient in the first term is at least `lambda0=lambda-a`.
Young's inequality gives, with `DeltaPhi'=Phi'(r)-Phi'(s)`,

    DeltaPhi' (br-cs)
      >=(lambda0/2)DeltaPhi'(r-s)
        -(1/(2lambda0))s^2[DeltaPhi'/(r-s)](b-c)^2.

Since `Phi(r)=r^gamma`, the last bracket is at most
`gamma(gamma-1)s^gamma`. Reversing the two endpoints handles r<s.
Multiplication by the current's `−1/2` and integration gives exactly

    P <=−(lambda0/2)D_vertical
          +gamma(gamma-1)/(4lambda0) E_diag.

Thus the favorable small-power factor and the endpoint-minimum weight
are both correct. No density comparison is hidden in this step.

## Scope checks and the unresolved absorption

The mark integrals retain full small and large tails. The note gives the
correct conditional passage for the signed current, rather than applying
monotone convergence to a signed expression. It also retains physical
transport and local-cutoff boundary requirements. These are essential
for heavy-tail orders without an automatic first velocity moment.

CPE32, blob `29138241c1f7d8a2d1e708a472d3381a7df86ee1`, is a comparison
for a fixed coefficient feature under an explicit local density ratio.
RPI32, blob `a78d0ff5da41a1e8a4c3ff2fc4fd29ce95cea5c3`, supplies a global
Jensen gap and a half-amplitude score estimate for the same fixed feature.
Neither identifies TAF26's physical mark w with an independent Hilbert
feature mark. MEB32, blob `6d96b79360382abc8ca3b89eda3199a88d09fa51`,
shows that this moving-mark summation issue is real for one fixed row.
The extra own-amplitude identity therefore creates a useful positive
budget but does not, as written, pay E_diag. The source does not claim
otherwise.

I directly inspected the primary local paper
https://arxiv.org/html/2610.13921v1 . Its Section 7 uses a Gaussian matrix
observer and an actual comparison of coefficient-gradient energies. This
supports the stated motivation only. A minor locator clarification is
that equation (42) is in Section 7, while equation (43) is in Section 8.
No nonlocal theorem is being imported from that paper.

The next test is the full marked native current with its compatible field
or source information retained. An arbitrary rough row and a frozen smooth
prior are not enough to justify coefficient-square absorption by the
positive density dissipations alone.
