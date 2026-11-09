# Local native corrections and posterior orthogonality

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: LNC.
Status: **exact algebraic classification in an explicit local class**.

This note checks a proposed way to use the native live field in DCA:
integrate the term involving `F L_q(C u)` by the physical product rule,
and cancel the resulting derivative of `E[F u(O)]` by a small native
correction. The result below classifies corrections depending locally
on the current field value and its ordinary observed mean. It does not
exclude a history, path, nonlocal, or risk-sized potential, and supplies
no no-go theorem for the authoritative problem.

## 1. Binary universality is an explicit hypothesis

Let `0<=F<=1` be a random live value, `I in {0,1}` a reference bit,
and `O` an arbitrary observation. Put
\[
u=E[F\mid O],\qquad d=E|F-I|.
\tag{LNC1}
\]
Let `chi:[0,1]^2 -> R` be a fixed finite Borel function whose relevant
expectations exist, and consider the LOCAL correction
\[
K_\chi=E\chi(F,u).
\tag{LNC2}
\]
A uniform native-small claim means, for example,
\[
|K_\chi|\le\omega(d)
\quad\hbox{for EVERY such joint law and observation},
\qquad \omega(0)=0.
\tag{LNC3}
\]
Only the binary consequence of this assumption is needed below:
`K_chi=0` for every law with `F=I in {0,1}` and every observation.
It is a substantive universality hypothesis. A correction known small
only on a narrower, dynamically constrained family need not satisfy it.
The statement also applies pointwise in any fixed external parameter
if that parameter's binary universality is assumed.

Take a constant observation and a Bernoulli field of arbitrary mean
`u in [0,1]`. Binary universality forces the EXACT endpoint relation
\[
(1-u)\chi(0,u)+u\chi(1,u)=0,
\qquad 0\le u\le1.
\tag{LNC4}
\]
Conversely LNC4 makes the correction zero for every binary field under
every observation, by conditioning on `O`.

## 2. Projection onto an identically zero orthogonality term

Define
\[
g(u)=\chi(1,u)-\chi(0,u),\qquad
\rho(f,u)=\chi(f,u)-(f-u)g(u).
\tag{LNC5}
\]
LNC4 is equivalent to
\[
\chi(0,u)=-ug(u),\qquad
\chi(1,u)=(1-u)g(u),\qquad
\rho(0,u)=\rho(1,u)=0.
\tag{LNC6}
\]
Whenever the terms are integrable, conditional orthogonality gives
\[
\boxed{\quad K_\chi=E\rho(F,u),\qquad
 E[(F-u)g(u)]=0.\quad}
\tag{LNC7}
\]
Thus a universally native-small local correction reduces exactly to
an endpoint-vanishing field term. The part affine in the field is an
identically zero expectation, not a new signed-current payment.

For example, suppose `chi` is uniformly Lipschitz in its first argument
with constant `L`. Then `|g|<=L`, `rho` is `2L`-Lipschitz in that argument,
and
\[
|\rho(F,u)|\le2L\min(F,1-F)\le2L|F-I|,
\qquad |K_\chi|\le2Ld.
\tag{LNC8}
\]
So in this regularity class binary universality is also sufficient for
a linear native-small bound. Other uniform endpoint moduli give their
corresponding bounds; LNC7 itself does not assume Lipschitz regularity.

If instead `u_I=E[I|O]` is used, the analogous decomposition still
holds algebraically, but its affine part is now
\[
E[(F-u_I)g(u_I)]=E[(F-I)g(u_I)].
\tag{LNC9}
\]
It is bounded by `||g||_infinity d` when `g` is bounded. It is not
silently set to zero under the wrong ordinary posterior.

## 3. The first-moment and quadratic product-rule class

In the affine-field class `chi(f,u)=a(u)f+b(u)`, LNC4 gives
`b(u)=-u a(u)`. Hence every binary-universal correction in this class
is IDENTICALLY zero in expectation for arbitrary live `F`.

More generally, take
\[
\chi(f,u)=\psi(f)+a(u)f+b(u).
\tag{LNC10}
\]
Binary universality determines
\[
b(u)=-u a(u)-(1-u)\psi(0)-u\psi(1),
\]
and consequently
\[
\boxed{\quad
K_\chi=E\{\psi(F)-(1-F)\psi(0)-F\psi(1)\}.
\quad}
\tag{LNC11}
\]
The surviving correction is a field-only endpoint-vanishing quantity.
Its expectation is independent of the observation channel. In
particular, adding an affine first-moment term cannot manufacture a
new observation-dependent native-small correction in this class.

For the ordinary squared-loss calculation, write
\[
S=E[F u(O)]=E[u(O)^2].
\tag{LNC12}
\]
Any proposed cancellation by a linear combination of these two
potentials is just a multiple of the SAME `S`. A nonzero such multiple,
even with fixed mass and first-moment adjustments, cannot vanish on all
binary laws: with a constant observation and Bernoulli mean `u`, it is
a nonzero quadratic polynomial in `u`, whereas those adjustments are
affine. It is therefore not a correction satisfying LNC3.

The familiar quadratic identity makes the distinction exact:
\[
\begin{aligned}
E(F-u)^2-E[u(1-u)]
&=E[F^2]-E[u]\\
&=-E[F(1-F)].
\end{aligned}
\tag{LNC13}
\]
The right side is native-small when `F` is near its bit. The observation
risk has not disappeared: it was subtracted explicitly on the left.
Using LNC13 to cancel its complete derivative is a rewriting of the
same risk identity, not an additional estimate of DCA's covariance.

## 4. What this says about the native product-rule probe

At a fixed positive copy floor Jensen holds for ANY clipped output test
`v`, with `f=C_tau v`:
\[
\int\mu(dz)q(z,w)|\Delta_w(C_\tau v)(z)|^2\nu(dw)
\le
\int P(do)\bar q(o,w)|\Delta_wv(o)|^2\nu(dw).
\tag{LNC14}
\]
The same independent noise is used at the actual source, with `q` attached
to that source. Cauchy--Schwarz therefore pays
`2 int mu q Delta F Delta(C_tau v)` by any chosen fraction of the
right-hand copied energy plus the reciprocal fraction times the native
bracket. The strict comparison `q<=C(q-A_0)` is valid when `A_0<lambda`.
The bounded native drift is paid as in CTP/CPB. These are consequences
of the inherited CTP product-rule and energy mechanism, not a new estimate.

Two posterior choices must be distinguished:

- For `v=u_F=E[F|O]`, the product-rule endpoint is
  `E[F u_F(O)]=E[u_F(O)^2]`, as in LNC12. The copied square in LNC14 is
  the LIVE-FIELD analogue. It is not literally DCA's immutable-bit square.
- For `v=u_I=E[I|O]`, LNC14 can use a reserved part of the ACTUAL DCA
  negative square. But the product-rule endpoint is instead
  `E[F u_I(O)]=E[u_I(O)^2]+E[(F-I)u_I(O)]`. The extra term has amplitude
  at most `d`; its derivative has not thereby acquired a small total
  variation bound. This is exactly the posterior distinction in LNC9.

In either product-rule calculation there remain the derivative of the
corresponding endpoint potential and the time/transport derivative of
the CURRENT copied test. LNC10--13 explain the local native-small
classification when the test is the live-field posterior. With the
immutable-bit posterior, the displayed native-small error derivative
must additionally be retained. In neither case does the calculation
alone cancel DCA's complete coefficient covariance. A bounded test
against the native `T F` is not a bound for the derivative of
`C_tau v`.

Native-small AMPLITUDE alone also says nothing about the total variation
of its derivative. For example `chi_tau(f,u)=f(1-f)sin(tau/epsilon)`
satisfies a uniform amplitude bound by `d`, while its time variation
can grow like `d/epsilon`. A signed exact potential can still be useful,
but its derivative cannot be replaced by a small positive error without
an additional estimate.

This classification does not concern corrections comparable to the
OBSERVED risk. Such a correction can be order one even when `d=0`,
and may intentionally change the entropy or covariance structure.
CTJ-type risk-sized potentials, nonlocal corrections, physical history,
and any estimate using additional kinetic hypotheses remain outside
LNC3. The remaining native signed-current problem is unchanged.

## Supporting provenance

- CTP, `classical_native_transport_and_collision_payment.md`,
  blob `683475ca7ed9fd1d5e7433afd457e4116e866789`, especially CTP11.
- CPB, `classical_prelimit_common_folded_transport_bridge.md`,
  blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`, especially CPB11.
- DCA, `deterministic_first_source_ages_and_paid_copy_faces.md`,
  blob `e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646`.

The parent requested this exact local classification after the product-
rule probe. It is not presented as a broad obstruction to a complete
native current estimate.

## Revision record

Version 1, blob `a739cecb803f722b093d83be36dafa77d91b952a`, is preserved
at `../versions/local_native_corrections_and_posterior_orthogonality_v1.md`.
The parent caught a posterior-scope ambiguity in Section 4. Version 2
states Jensen for an arbitrary clipped test, distinguishes the live-field
square from the actual immutable-bit DCA square, and retains the additional
native-small endpoint ERROR AND ITS UNPAID DERIVATIVE for the latter test.
The algebraic classification LNC1--13 is unchanged.
