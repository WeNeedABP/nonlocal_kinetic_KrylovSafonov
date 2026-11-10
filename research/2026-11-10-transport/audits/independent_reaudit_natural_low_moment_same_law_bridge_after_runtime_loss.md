# Fresh audit of the natural low-moment same-law bridge after runtime loss

Date: 2026-11-10 UTC. Auditor: /root/old_prior_current.
Audited source: NLI,
`notes/natural_doob_linear_fidelity_and_low_moment_source_score.md`,
exact blob `ab373839124c55a376b0e9a88ee5009fe2c7dba8`.

Verdict: **NO_GAP_FOUND in the stated auxiliary scope**. The conclusion
remains conditional on the explicit original native and normalized-modulus
inputs. No closing estimate for the common transport or original even-row
covariance is certified.

## Recovery provenance

An earlier local audit was frozen as
`540c759102bbe703bbde7df1d229982b55d2d32c`. Its exact bytes became
unavailable after the shared runtime failure around 09:55 UTC, and its
blob was not found remotely during recovery. This file is a fresh audit
of the exact rescued NLI source, not a reconstruction falsely presented
under that older hash. NLI itself was recovered byte for byte and its
remote blob matched the stated ab373839 hash.

For this audit the complete NLI text was read again. The exact GSR,
CFL, SRC and SCF texts were fetched or reread in the current tool
session, and the proofs below were reconstructed. This audit records
mathematical checks, not new numerical or local execution tests.

## 1. Natural weight, finite source and correct path law

NLI fixes \(m=d+\sigma>1\), \(r=c_m\langle v\rangle^{-m}\),
\(g=\varepsilon r\), and a sufficiently small fixed amplitude.
The product/reflected channel
\[
 K(v,dy)=g(v)[r(y)+r(2v-y)]\,dy
\]
is increment-even, has rate \(2g(v)\), and is dominated by the
original stable row. Its product part is genuinely marked, while the
remaining physical jumps are retained.

The switch from CFL's fast weight to the exponent exactly \(m\)
is justified by GSR's two-sided potential bound
\(\lvert L_qg\rvert\le Cg\). After the independent product-start tilt,
the exact path density is
\[
 Z_S=g(V_S)a_0^{-1}
       \exp\!\left[-\int_0^S L_qg/g\right]
\]
at bounded stopping ages, with fixed \(a_0=\int r_0g>0\).
The bound \(Z_S\le C_T\) is uniform in the original native
approximation and smallness parameter. It refers to the actual
conservative changed law, with the same paths, true exits and bit.

The product receiver becomes the constant reset of rate
\(a=\int rg\) into \(\eta=rg/a\). If \(r_0=r\), the transformed
initial velocity density is precisely \(\eta\); otherwise the
separate product-birth premise is retained. NLI does not silently
assign evenness or full global stable comparability to the changed
kernel.

## 2. Linear spatial fidelity and stopping moments

For \(f\in[0,1]\) and \(I\in\{0,1\}\), absolute bit deficit is affine
in \(f\). Therefore the exact receiving identity is
\[
 \int K(v,dy)|f(y)-I|
 =2g(v)|f(v)-I|+(1-2I)L_Kf.
\]
Increment pairing gives
\(\lvert L_Kf\rvert\le C\int|\delta_w^2f|\nu(dw)\).
The full clipped-curvature term in NLI1, rather than ordinary risk
alone, pays the right side after integration. Receiving marks which
cause the old exit remain included.

For \(\theta=\int\eta(y)f(t,x,y)\,dy\), positivity and
\(\eta\le \|g\|_\infty r/a\) yield
\[
 g(v)|\theta-I|
 \le (\|g\|_\infty/a)\int K(v,dy)|f(y)-I|.
\]
Keeping the endpoint factor \(g(V_t)\) in the exact likelihood pays
the changed-law integral of the spatial deficit. The potential and
normalizer are fixed; the old true-exit event contributes only the
stated bounded-loss error. This proves NLI4 with the claimed linear
\(D+e\) rate.

For every bounded stopping age \(S\) and \(0\le P\le m\),
\[
 E^g\langle V_S\rangle^P
 \le C_T a_0^{-1}\sup_v[g(v)\langle v\rangle^P]<\infty.
\]
This is an endpoint-density argument, so it does not assume an
original \(P\)-moment. The endpoint \(P=m\) is legitimate. Since
\(m>1\), a fixed moment strictly above one exists in every allowed
dimension and stable order.

NLI's noisy logarithmic face retains the normalized-modulus
hypothesis and the prescribed fixed-\(\alpha\) classical/exit limit.
Its use of the CBF ballistic face also retains a first velocity
moment and the actual observation \(X+\tau V+W_\tau\); no arbitrary
smooth prelimit is assigned an \(\alpha\)-uniform derivative bound.

## 3. All fixed shot moments and the velocity interpolation

The designated transformed count has deterministic intensity \(a\)
even in the filtration containing the bit. Its deterministic-kernel
Poisson moment formula is valid without independence from the
physical state. For
\(S_t=\int_0^t e^{-(t-s)/\ell}\,dN_s\),
the partition formula in NLI gives one factor
\[
 a\int_0^t e^{-|B|(t-s)/\ell}ds\le a\ell/|B|
\]
for each block \(B\). Every partition of \(k\ge1\) indices has
at least one block. Thus, for fixed integer \(k\),
\(E S_t^k\le C_{a,k}\ell\) when \(0<\ell\le1\).
The seed and the factor \((a\ell)^{-1}\) give
\[
 E L_\ell(t)^k\le C_{a,k,T}\ell^{1-k}.
\]
There is no moment loss hidden in a changing \(k\): \(k\) is fixed
before the native parameter tends to zero.

Choose \(1<p<m\) and integer \(k\) with \(pk/(k-1)\le m\).
Hölder gives
\[
 E[L_\ell |V|^p]
 \le (E L_\ell^k)^{1/k}
      (E|V|^{pk/(k-1)})^{(k-1)/k}
 \le C\ell^{-(1-1/k)}.
\]
Integration over the finite physical horizon proves NLI7. In
particular the exponent \(\kappa=1-1/k\) is correct.

## 4. Risk and color flux on the actual recent cohort

Let \(U=|\theta-I|^2\le1\). NLI4 gives
\(E\int U\,dt\le C\alpha\). On the same path-time measure,
Cauchy--Schwarz and SRC's exact \(E L_\ell^2\le C/\ell\) yield
\[
 E\int L_\ell U\,dt
 \le (E\int L_\ell^2dt)^{1/2}(E\int U^2dt)^{1/2}
 \le C\ell^{-1/2}\sqrt{\alpha}.
\]
Testing the recent spatial posterior by \(\theta\) proves NLI8.

For any \(q>1\) and the binary spatial posterior \(B\),
\[
 E[|I-B|^q\mid t,x]
 =B(1-B)^q+(1-B)B^q
 \le 2B(1-B).
\]
Consequently the total variation of
\(E_\ell=\int v(I-B)\,d\nu_\ell\), integrated over time, is
bounded by
\[
 \left(2\int r(n_\ell)\,dt\right)^{1-1/p}
 \left(\int |v|^p\,d\nu_\ell dt\right)^{1/p}.
\]
Substituting the two proved bounds gives exactly
\[
 C\ell^{-\theta/2-\kappa/p}\alpha^{\theta/2},
 \qquad \theta=1-1/p,
\]
as in NLI9. This uses a finite tagged occupation measure and its own
posterior; no derivative of \(B\), fourth moment, or receiving
normal trace is inserted.

The relative first score of the fixed Student spatial copy bounds
the copied posterior gradient by \(C/\rho\). Thus the ordinary
color-flux term in SCF's exact decomposition has the NLI10 bound.
The common conditional mean-velocity term is a distinct term and
is explicitly left unpaid.

## 5. Copied source, limit order and the proposed diagonal

SCF's source argument applies to the same natural law because NLI4
supplies its ordinary spatial \(C/z\) trace and SRC supplies its
exact shot moments and componentwise seed. For a common spatial-only
copy, that seed gives
\[
 r(p)+\int|u-U|^2p\le e^{t/\ell}r(q).
\]
The source is exactly \((p-q)/\ell\). Its Brier action and refit are
therefore at most \(Ce^{T/\ell}\ell^{-3/2}z^{-1/2}\) after
physical-time integration. This is a copied same-prior estimate;
the physical risk alone is not pushed through a noise channel.

With
\[
 \rho_\alpha=\alpha^\beta,\quad
 z_\alpha=\beta\log(1/\alpha),\quad
 \ell_\alpha=c/\log z_\alpha,
 \qquad c>2T,\quad0<\beta<\theta/2,
\]
the source/refit bound becomes
\[
 C(\log z_\alpha)^{3/2}z_\alpha^{T/c-1/2}\to0.
\]
The color-flux score becomes a fixed power of \(\log z_\alpha\)
times \(\alpha^{\theta/2-\beta}\), and also tends to zero.
The ordinary copied fine risk is \(C/z_\alpha\to0\).
For sufficiently small \(\alpha\), the age lies in \((0,1]\) and
\(\alpha z_\alpha\le1+\sigma\), as required.

The explicit choice \(p=(m+1)/2\) has
\(\theta=(m-1)/(m+1)>0\). The integer condition is equivalent to
\(k\ge2m/(m-1)\), so NLI's strict inequality is sufficient.
The stated range
\(0<\beta<(m-1)/[2(m+1)]\) is therefore correct, including
\(d=1\) and arbitrarily small positive \(\sigma\).

All source ages and copy scales are fixed while the classical
approximation and actual exit errors are removed at fixed
\(\alpha\). No unproved uniformity of those errors over the final
diagonal is used.

## 6. Scope fence and reproducible evidence

The checked result pays a particular spatial-only copied source,
its old-prior refit, and one ordinary colored-flux contribution on
one legal diagonal. It does not identify the spatial-only and
ballistic source maps; it does not pay a whole copy-age current;
and it does not turn the critical \(R/\tau\) estimate into an
integrable clock.

Load-bearing exact versions reread for this audit:

- NLI: `ab373839124c55a376b0e9a88ee5009fe2c7dba8`.
- GSR: `3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4`.
- CFL: `78b977763852b4f062973019e640907d09d831bd`.
- SRC: `0902b10295b966c4f4f785e91f00b5370c97144e`.
- SCF: `f7a6b462c9564c8b0380d8ed564c6c55aae382d7`.

The TBC/CBF interfaces retain their separately stated hypotheses
and audits. No additional theorem about fixed-time terminal
densities, spatial uniform integrability, or native communication
is used. The next mathematical action remains an estimate of the
unpaid same-prior common transport / original even-row covariance.
