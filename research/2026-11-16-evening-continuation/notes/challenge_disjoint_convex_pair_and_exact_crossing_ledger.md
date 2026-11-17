# A disjoint convex pair and its exact signed crossing ledger

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: **DCP26**, version 1.
Status: complete elementary native identity and budget; no source closure.

This isolates a signed object that ignores all jumps confined to one
gray microstructure. Two smooth convex functions of the SAME harmonic
future field have disjoint supports. Their mixed carré is nonpositive,
and its negative counts only jumps between the two separated supports.
The full actual ordinary and reset-counted budgets follow from
bit-relative supporting-line defects. The instantaneous fresh source
remains a distinct trace; an off-diagonal posterior-risk use is left
to a separate investigation.

## 1. One exact smooth pair

Fix
\[
 0<a_0<a<b<b_1<1 .
\]
Choose nonnegative smooth probability densities \(k_0,k_1\) compactly
supported in \((a_0,a)\) and \((b,b_1)\), respectively.
Let \(m_j=\int s k_j(s)\,ds\), and define on the real line
\[
 f_0(u)=\frac1{m_0}\int(s-u)_+\,k_0(s)\,ds,\qquad
 f_1(u)=\frac1{1-m_1}\int(u-s)_+\,k_1(s)\,ds.               \tag{DCP1}
\]
These functions are smooth and convex. On \([0,1]\),
\[
 f_0(0)=1,\ f_0(1)=0,\qquad f_1(0)=0,\ f_1(1)=1,
\]
\[
 0\le f_0(u)\le1-u,\qquad 0\le f_1(u)\le u,\qquad
 f_0(u)f_1(u)=0.                                         \tag{DCP2}
\]
The chord bounds use convexity and the endpoint values.
The product vanishes because \(f_0=0\) for \(u\ge a\) and
\(f_1=0\) for \(u\le b\), with \(a<b\).
Both are linear near their nonzero bit endpoint.
All constants in this note may depend on this fixed pair.

For an immutable bit \(i\in\{0,1\}\), use its supporting-line defect
\[
 F_{j,i}(u)=f_j(u)-f_j(i)-f_j'(i)(u-i),\qquad j=0,1.        \tag{DCP3}
\]
Convexity and bounded derivatives on \([0,1]\) give
\[
 0\le F_{j,i}(u)\le C|u-i|.                               \tag{DCP4}
\]
The drift of \(F_{j,i}\) on a martingale is exactly that of \(f_j\),
because their difference is affine. This is the form needed for
the true reset-counted estimate below.

## 2. Exact pre-reward mixed carré

Use the same actual smooth-stage native natural law, immutable
label \(I\), future reward \(Y\in[0,1]\), and pre-reward harmonic
field \(U(t,x,v)\). All original full-row bounds, increment evenness,
canonical natural drift and actual product-source conventions are
unchanged. Write
\[
 \mathcal A=\partial_t+v\cdot\nabla_x+L_q^g,\qquad
 \mathcal AU=0
\]
before the reward strip. Let \(U'=U(t,x,v+w)\), and put
\[
 J_j(t,x,v)=
 \int Q(t,x,v,w)\,[f_j(U')-f_j(U)-f_j'(U)(U'-U)]\,\nu(dw).
                                                                  \tag{DCP5}
\]
The chain rule gives
\[
 \mathcal A f_j(U)=J_j\ge0.                                \tag{DCP6}
\]
At an individual smooth stage the integral is finite: the small-mark
remainder is quadratic, and the complete large natural rate is finite.
No uniform derivative bound along the native sequence is assumed.

Define
\[
 \begin{split}
 \mathcal C(t,x,v)
 &:=-\Gamma_q^g(f_0(U),f_1(U))\\
 &=-\int Q\,[f_0(U')-f_0(U)][f_1(U')-f_1(U)]\,\nu(dw).
 \end{split}
\]
The endpoint products in DCP2 vanish, so the exact integrand identity is
\[
 -[f_0(u')-f_0(u)][f_1(u')-f_1(u)]
       =f_0(u)f_1(u')+f_1(u)f_0(u')\ge0.                 \tag{DCP7}
\]
Thus
\[
 \mathcal C
 =\int Q\,[f_0(U)f_1(U')+f_1(U)f_0(U')]\,\nu(dw)\ge0.     \tag{DCP8}
\]
It vanishes for every jump whose endpoint values do not meet the
two separated supports \(u<a\) and \(u'>b\), in either order.

Applying the exact product rule to the identically zero function
\(f_0(U)f_1(U)\), including the full kinetic transport and natural
jump generator, yields
\[
 \boxed{\quad
 \mathcal C=f_0(U)J_1+f_1(U)J_0,\qquad
 0\le\mathcal C\le J_0+J_1 .
 \quad}                                                   \tag{DCP9}
\]
This is an equality of the COMPLETE currents, not a lower estimate
obtained by dropping a rough-row term. No receiving symmetry of
\(q\) is used.

For fixed stricter levels \(0<\underline a<a_0\) and
\(b_1<\overline b<1\), let
\[
 c_{\rm sep}=f_0(\underline a)f_1(\overline b)>0.
\]
Monotonicity then gives
\[
 \mathcal C(t,x,v)\ge
 c_{\rm sep}\int Q\,
  {\bf1}_{\{\min(U,U')\le\underline a,\
                      \max(U,U')\ge\overline b\}}\,\nu(dw).
                                                                  \tag{DCP10}
\]
For an upper bound, its integrand is at most the indicator that
one endpoint is below \(a\) and the other above \(b\).
The two gaps are fixed; no limit of vanishing support separation
is taken.

## 3. Full reward chronology and actual count budgets

For a future SPATIAL TIME AVERAGE, let \(R_t\) denote reward already
accumulated. On the whole horizon,
\[
 M_t=R_t+U(t,Z_t)=E[Y\mid\mathcal F_t],\qquad 0\le M_t\le1.
\]
Its actual jump is \(\Delta_wU\). Before the reward interval,
\(R_t=0\), so \(M_t=U(t,Z_t)\).
On the whole horizon define
\[
 \widehat J_j(t)=
 \int Q(t,Z_t,w)
 [f_j(M_t+\Delta_wU)-f_j(M_t)-f_j'(M_t)\Delta_wU]\,\nu(dw)
 \ge0.                                                     \tag{DCP11}
\]
The compensated semimartingale formula for
\(F_{j,I}(M_t)\) has drift \(\widehat J_j\).
The accumulated continuous reward must be included; the forced
remaining field alone is not a martingale after reward starts.

Let \(C_t\) count genuine later constant-rate \(a_*\eta\) product
resets, beginning at zero after the first product birth.
Ordinary expectation gives
\[
 E\int_0^H\widehat J_j(t)\,dt
 =E[F_{j,I}(Y)-F_{j,I}(M_0)]
 \le C E|Y-I| .                                           \tag{DCP12}
\]
For the count-times-defect product formula, the receiving value
at a true reset is \(R_t+U(t,X_t,v)\). Consequently
\[
 \begin{split}
 E[C_HF_{j,I}(Y)]
 ={}&E\int_0^H C_{t-}\widehat J_j(t)\,dt\\
 &+a_*E\int_0^H\int\eta(v)
          F_{j,I}(R_t+U(t,X_t,v))\,dv\,dt .
 \end{split}                                             \tag{DCP13}
\]
Both terms on the right are nonnegative. The true receiving value,
rather than a pre-reset value, follows from the jump cross term
\(\Delta C\,\Delta F\). This is the same actual reset count and
parent path as in NLA; no independent receiver continuation is
substituted.

Using DCP4,
\[
 E\int_0^H(1+C_t)\widehat J_j(t)\,dt
       \le C E[(1+C_H)|Y-I|].                              \tag{DCP14}
\]
On any pre-reward strip \(J\), \(\widehat J_j=J_j(t,Z_t)\), so DCP9
implies
\[
 E\int_J(1+C_t)\mathcal C(t,Z_t)\,dt
       \le C E[(1+C_H)|Y-I|].                              \tag{DCP15}
\]
The terminal-count variant follows using
\(E[C_H\mid\mathcal F_t]=C_t+a_*(H-t)\).
In particular the exact native ordinary and counted fidelity
budgets \(O(\delta)\) pay the complete actual mixed crossing
occupation by \(O(\delta)\).

Using the concave affine-chord deficits
\(1-U-f_0(U)\) and \(U-f_1(U)\) directly in DCP13 would reverse their
drift sign and would not justify the same nonnegative-term argument.
The bit-relative convex supporting-line defects DCP3 avoid that error.

## 4. What remains at the literal fresh product source

Let \(\mathfrak m_i(dt,dx)\) be the actual parent source measure
with the original immutable bit, including its prescribed birth
record and weights. The fresh velocity remains exactly \(\eta(v)dv\).
The literal source crossing term is
\[
 \begin{split}
 \mathcal C_B
 &=\sum_i\int\mathfrak m_i(dt,dx)\int\eta(v)\mathcal C(t,x,v)\,dv\\
 &=\sum_i\int\mathfrak m_i(dt,dx)\int\eta(v)
                  [f_0(U)J_1+f_1(U)J_0]\,dv .             \tag{DCP16}
 \end{split}
\]
The equality is exact. It does not supply a bound on this source
trace from DCP15, whose occupation is the actual ordinary or
count-weighted path occupation. Nor does DCP13 bound the source
of \(J_j\): it bounds the receiving VALUE of the defect \(F_{j,I}\).

The source differs materially from a raw \(\Gamma U\), a smooth-gray
\(\Gamma\Phi(U)\), or an absolute-transport term. In DCP16 the
opposite convex factor kills all internal contributions of \(J_j\)
when the field is in its own transition region. Equivalently,
DCP8 contains only one-jump transitions between the separated
supports. The RGT/GTC microstructure examples therefore do not
contradict a possible estimate for this exact term.

An off-diagonal risk built from the observed pair \(f_0(U),f_1(U)\)
may preserve the sign DCP9. Establishing its actual source ledger,
coarse/fine faces, and connection to the immutable native bit is a
separate open task. This note does not infer a favorable source
sign from the pointwise physical product \(f_0(U)f_1(U)=0\).

## 5. Provenance and scope

This calculation uses only the classical chain/product formulas and
the exact native reset-count convention, reconstructed above.
The source/age distinction is consistent with BAT26 and SLB26.
SLB's single convex hinge already gives a positive actual crossing
budget; the specific additional feature here is an EXACT mixed
carré with disjoint smooth supports, eliminating all same-region
gray jump terms algebraically.

Exact local context:

- NLA v2, **a0b78dd9cf86ae5c47327a3028c7754b878fd8e9**:
  actual law, original immutable bit, canonical natural drift,
  true product resets and future reward.
- NSM26 v1, **d1f525f036e9748beae35ca0737cdaa502488983**:
  accumulated-reward chronology and full count-times-receiving value.
- SLB26, \`native_separated_level_crossings_and_exact_receiving_boundary.md\`:
  full physical cutoff payment and the unresolved newborn-age
  boundary trace.
- GTC26 v1, **f3b1e327575ff1359550a885592dce3d20fb42f3**:
  actual one-color divergence of gray-localized absolute transport
  with uniformly paid separated crossings.

The author supplied the pair and exact algebra; the parent requested
testing its off-diagonal source use, delegated separately to the native
worker. No complete source inequality or target resolution is claimed.

