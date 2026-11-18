# Exact posterior covariance and paid moving-test errors on the Doob law

Date: 2026-11-18 UTC. Author: /root/native_current.
Identifier: **NPT31**, version 1.
Status: auxiliary identities, a genuine error-band stop, and quantitative
posterior time-variation bounds; independent audit requested. The exact
signed gate DQC16 is still unproved.

The current can retain its signed posterior covariance rather than its
square-completion penalty. The native material transport is paid on the
actual source law. To use it with a moving posterior, one must also
control the posterior's time variation. This note supplies that technical
control after an inexpensive genuine native error stop. It does not
identify the signed covariance with a favorable transport term.

## 1. The direct common law and a genuine raw-error band

Use DQC31 v1's actual law \(\mathbb Q\), reference even row \(q\),
density \(D\le1/m_0\), forward entropy \(K_{\mathbb Q}\), and normalized
tempered observer \(G_r\). The actual row is \(q^h=q s\), together with
its full changed drift, exactly as in DQC3. Fix a terminal time \(T_*\)
and a positive floor \(r_f\), and put

\[
 r=T_*-t,\qquad \mathcal L_f=\log(T_*/r_f).
\]

The original CPB box-stopped clipped label satisfies
\(\mathbb E_P\sup|\operatorname{clip}W-I|^2\le C\varepsilon_j\),
where \(\varepsilon_j=C_H\alpha+o_j(1)\), by NDT31.
The actual raw overshoot supremum satisfies
\(\mathbb E_P O_j^2\le C_H\alpha^2+o_j(1)\) by CPB7. Therefore

\[
 \mathbb E_{\mathbb Q}
   \sup_{t\le H}|W_j(t\wedge\tau_j,Z_{t\wedge\tau_j})-I|^2
       \le {C\varepsilon_j\over m_0}.
 \tag{NPT1}
\]

Introduce the genuine, original-bit stopping time

\[
 \sigma_g=\inf\{t:
 |W_j(t\wedge\tau_j,Z_{t\wedge\tau_j})-I|\ge g\},
       \qquad 0<g<1/4.
 \tag{NPT2}
\]

Use the initial-time convention if already outside the band. Its actual
probability and therefore its unweighted Brier receiving mass obey

\[
 \mathbb Q(\sigma_g\le H)
                 \le {C\varepsilon_j\over m_0g^2}.
 \tag{NPT3}
\]

This includes opposite jumps and unbounded raw overshoots. The Brier
secant pays probability mass and does not require those raw receivers
to be replaced by the threshold \(g\). Stop the live original-color
measures at \(\tau_j\wedge\sigma_g\), retaining one receiving measure
for simultaneous exits. No observation-dependent stop is introduced.

For \(g=\alpha^\eta\), \(0<\eta<1/2\), NPT3 vanishes after the
fixed-alpha classical limit. DQC's coarse face loses only this
vanishing mass. Every live source now satisfies the deterministic
bound \(|W_j-I|<g\), and is on its own branch of the fold.
DQC's fine domination and exponential pair estimate still apply.
In fact no separate bad-source deletion is needed at that face.

## 2. Exact signed covariance, without square completion

With these live measures define

\[
 P_i(y)=\int G_r(y-\Xi_rz)\,d\mu_i^{\mathbb Q}(z),\quad
 P=P_0+P_1,\quad u=P_1/P.
\]

At a fixed output let \(\Pi_y(di,dz)\) be the conditional probability
with numerator \(G_r(y-\Xi_rz)d\mu_i^{\mathbb Q}(z)\). For each
physical mark the original reference row is \(q(t,z,w)\). The
coefficient field in the exact PBS/DQC current is

\[
 \boxed{\quad
 \mathscr W^w(y)=P(y)\operatorname{Cov}_{\Pi_y}(I,q(\cdot,w)).
 \quad}                                                     \tag{NPT4}
\]

Indeed \(\operatorname{Cov}(I,q)=u(1-u)(\mathbb E[q|I=1,Y]
-\mathbb E[q|I=0,Y])\). The common observer subtraction cancels.

Let

\[
 \mathcal A_r={1\over2}\iint
   [\mathsf A^wP+(\mathsf A^w)'P'](\delta_wu)^2dy\,\nu(dw),\qquad
 \mathcal X_r=\iint(\delta_w\mathscr W^w)(\delta_wu)dy\,\nu(dw).
 \tag{NPT5}
\]

Then \(J_q=\mathcal A_r+\mathcal X_r\), with
\(\mathcal A_r\ge\ell\mathcal D_r\). On finite mark annuli,
output translation and evenness in the **reference mark** give

\[
 \boxed{\quad
 \mathcal X_r=-2\int P(y)\int
       \operatorname{Cov}_{\Pi_y}(I,q(\cdot,w))\,
                  [u(y+D_rw)-u(y)]\,\nu(dw)dy .
 \quad}                                                     \tag{NPT6}
\]

All full-mark passages use the paired expression first; an unpaired
small-mark absolute integral is not asserted.

Thus DQC16 can retain the exact signed quantity

\[
 \mathcal A_r-\ell\mathcal D_r/4+\mathcal X_r.
 \tag{NPT7}
\]

No coefficient square \(\mathcal V_r\) is needed in this formulation.

There is an exact calibration showing why this distinction matters.
For two equal weighted point-source populations and an even observer,
center their means at opposite points. Then \(P(-y)=P(y)\),
\(u(-y)=1-u(y)\), and \(Q(P)=P u(1-u)\) is even. If the conditional
coefficient difference is constant in the output at each mark,
\(\mathscr W^w=c(w)Q(P)\). Under \(y\mapsto-y-D_rw\),
\(\delta_w\mathscr W^w\) changes sign and \(\delta_wu\) does not.
Therefore its signed output integral is zero, even though the
corresponding square-completion penalty can be strictly positive.

## 3. The bit can be replaced by the actual classical field

Set \(\bar W(y)=\mathbb E_{\Pi_y}W_j(t,Z)\). The live band gives

\[
 |\bar W(y)-u(y)|\le g
                     \quad\hbox{at every output }y.
 \tag{NPT8}
\]

The exact covariance replacement is

\[
 \operatorname{Cov}(I,q)=\operatorname{Cov}(W_j,q)
                              +\operatorname{Cov}(I-W_j,q).
 \tag{NPT9}
\]

TKH's first two relative derivative bounds imply, uniformly for
arbitrary positive source populations,

\[
 \|\partial_{D_r}u\|_\infty\le C r^{-1/\sigma},\qquad
 \|\partial_{D_r}^2u\|_\infty\le C r^{-2/\sigma}
 \tag{NPT10}
\]

in the scaled physical direction. Equivalently,
\(|\delta_w^2u|\le C\min(|w|^2r^{-2/\sigma},1)\).
Both \(q(t,z,w)\) and its output conditional average are even in \(w\)
and bounded by \(\Lambda'\). Pairing NPT6 therefore gives

\[
 |\mathcal X_r-\mathcal X_r^{\,W}|
 \le {C\over r}
       \sum_i\int |i-W_j(t,z)|\,d\mu_i^{\mathbb Q}(z)
 \le {Cg\over r},
 \tag{NPT11}
\]

where \(\mathcal X_r^{\,W}\) is NPT6 with covariance of \(W_j,q\).
The earlier ordinary-time native fidelity gives the alternative
bound \(C\alpha/(m_0r)+o_j(1)/r\). Either integrates to a vanishing
quantity on a polynomial age floor, in the prescribed order of limits.

The remaining field covariance has the actual same-output pair form

\[
 \operatorname{Cov}_{\Pi_y}(W_j,q)
 ={1\over2}\mathbb E_{\Pi_y\otimes\Pi_y}
       [(W_j(Z)-W_j(\widetilde Z))
                     (q(Z,w)-q(\widetilde Z,w))].
 \tag{NPT12}
\]

The two copies in NPT12 are conditional samples at the present output,
not independent physical descendants or a replacement for a receiver.
No favorable sign is assigned to this pair expression.

## 4. Complete L1 time variation of the moving populations

On the positive floor the direct-law population equation splits into

\[
\begin{split}
 dP_i(y)={}&
 \int [L_qG_r(y-\Xi_rz)-\partial_r^{\rm shape}G_r(y-\Xi_rz)]
                         d\mu_i^{\mathbb Q}(z)\,dt\\
 &+\int d\mu_i^{\mathbb Q}(z)\int
       q(s-1)[G_r(y-\Xi_r(z+(0,w)))-G_r(y-\Xi_rz)]\nu(dw)dt\\
 &-dD_i^{\rm rec}(t,y).
\end{split}
 \tag{NPT13}
\]

The free-chart material derivative cancels before taking norms.
The receiving measure is the actual box/band measure convolved at
its true receiver. There is no unrecorded transport tail.

The normalized kernel's L1 derivative bounds give

\[
 \|\delta_{D_rw}G_r\|_1
          \le C\min(1,|w|r^{-1/\sigma}),\qquad
 \|\delta_{D_rw}^2G_r\|_1
          \le C\min(1,|w|^2r^{-2/\sigma}).
 \tag{NPT14}
\]

Thus the first line of NPT13 has integrated L1 variation at most
\(C\mathcal L_f\), using the original even bounded reference row.
For the second line, two-sided forward-entropy duality with a scalar
parameter \(\eta\ge2\) gives the bound

\[
 \eta K_{\mathbb Q}+{C\mathcal L_f\over\eta}.
\]

Optimize when the unconstrained optimum is at least two, and otherwise
use two. Consequently the complete vector population variation obeys

\[
 \boxed{\quad
 \sum_i\|dP_i\|_{\operatorname{TV}(dt\,dy)}
 \le C[\mathcal L_f+K_{\mathbb Q}
                  +\sqrt{K_{\mathbb Q}\mathcal L_f}]
                       +D_{\rm rec}.
 \quad}                                                     \tag{NPT15}
\]

Here \(D_{\rm rec}\le\eta_{\alpha,j}/m_0+
C\varepsilon_j/(m_0g^2)\). All terms concern the actual law \(\mathbb Q\).
The estimate uses no derivative of the physical coefficient and no
uniform classical derivative of \(W_j\). In particular it is stronger
than merely asserting that \(u_t\) exists at a fixed stage.

The quotient rule for BV pairs gives the posterior variation bound

\[
 \int P^*(t,y)\,|du(t,y)|\,dy
       \le C\sum_i\|dP_i\|_{\operatorname{TV}(dt\,dy)}.
 \tag{NPT16}
\]

At a jump, \(P^*=\max(P_-,P_+)\) is admissible: both identities
\(P_+\Delta u=\Delta P_1-u_-\Delta P\) and
\(P_-\Delta u=\Delta P_1-u_+\Delta P\) give the same bound.
On the continuous part use its precise common value.
Regularize the positive populations if needed and remove the
regularization on the positive floor. The true finite receiving
secants are still handled by their separate mass bound.

## 5. The material moving-test error is now paid

For the backprojected posterior

\[
 b(t,z)=\int G_{T_*-t}(y-\Xi_{T_*-t}z)u(t,y)dy,
                    \qquad 0\le b\le1,
\]

the material derivative at a classical time is exactly

\[
 T b=\int G_r\,\partial_tu\,dy
                 -\int\partial_r^{\rm shape}G_r\,u\,dy.
 \tag{NPT17}
\]

The chart argument is fixed in the shape derivative; its physical
transport cancels. This formula is interpreted by time regularization
and NPT15--16 when the posterior has a BV time part.

The first term tested by the actual source error is

\[
 \sum_i\int(i-W_j)\int G_r\,du\,dy\,d\mu_i^{\mathbb Q}
                 =\int P(u-\bar W)\,du\,dy.
\]

NPT8 and NPT16 pay its total absolute value by \(Cg\) times NPT15.
The second term costs at most \(Cg\mathcal L_f\), by NPT14 and
\(|i-W_j|\le g\) at every live source. Thus

\[
 \left|\int\sum_i\int (i-W_j)\,T b\,d\mu_i^{\mathbb Q}dt\right|
 \le Cg[\mathcal L_f+K_{\mathbb Q}
              +\sqrt{K_{\mathbb Q}\mathcal L_f}+D_{\rm rec}],
 \tag{NPT18}
\]

with the corresponding bounded finite-receipt errors kept separately.
For \(r_f=\alpha^{\sigma K}\), \(g=\alpha^\eta\), \(0<\eta<1/2\),
the right side tends to zero at fixed theta after \(j\to\infty\).

The separately available native estimate is

\[
 \mathbb E_{\mathbb Q}\int|TW_j|dt
                \le {C_H\alpha+o_j(1)\over m_0}.
 \tag{NPT19}
\]

It pays bounded source tests against \(TW_j\). NPT18 supplies the
moving-posterior error needed when replacing the bit by the actual
field in such a weak identity. Neither estimate evaluates \(TW_j\)
at an independently shifted source.

## 6. What a transport integration must still retain

For a smooth bounded phase test \(b\), the exact raw product identity
under the actual law is

\[
 \mathcal A^{\mathbb Q}[(I-W_j)b]
 =(I-W_j)\mathcal A^{\mathbb Q}b
    -b\,\mathcal A^{\mathbb Q}W_j
    -\int q^h\,\delta_wW_j\,\delta_wb\,\nu(dw).
 \tag{NPT20}
\]

The actual asymmetric drift is included in
\(\mathcal A^{\mathbb Q}\). If one uses the original reference
generator instead, its full entropy-controlled first-difference
perturbation must be added. The raw classical or clipped versions can
be localized before their true receivers; no source/receiver exchange
is implicit in NPT20.

The term involving the moving posterior's **main** derivative,
rather than its small calibration error, does not vanish. For example,
\(\int P u\,du\) is one half of the derivative of
\(\int P u^2\), with its population derivative also retained.
Combining this with the reference-population equation reconstructs
the original Brier current. Discarding that derivative would convert
an exact identity into a false sign assertion.

Accordingly NPT11 and NPT18 remove two legitimate technical errors,
but the remaining quantity is still the actual signed field covariance
NPT12 coupled with the posterior increment in NPT6. Paying that
quantity requires a new use of the full kinetic history, shared field,
or sharp modulus. The material transport budget alone has not proved
DQC16, and this note does not claim otherwise.

## Frozen sources

- DQC31 v1, root_direct_doob_tempered_brier_current.md,
  blob 8b2f0dc47f39b83652e51bdf1b3de2193603f9b8, completely read.
- NDT31 v1, native_doob_clipped_drift_and_bracket_transfer.md,
  blob d1c353c52cdd3d31b3d178b70bc654b97038c5ce.
- CPB v2, research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md,
  blob 9c264371414cff9e6206dfe9c9abb6c36147c00d, completely reread;
  full material work, clipped semimartingale and raw-overshoot bounds.
- TKH29 v2, research/2026-11-18-morning-continuation/notes/native_tempered_kinetic_horizon.md,
  blob 5ed5d24c8d0f77d25510feb963c16cd8cf63296e.
- PBS29 v1, native_positive_brier_square_and_prior_heat.md in that
  morning folder, blob 208b71a3c871059dfeadddb36c26dec525af736c.
- NSC31 v1, native_selector_small_amplitude_conditional_contrast.md,
  blob 39ae1b235c0ea72cb27f4847828fd749e0ef315d, for the exact
  reflection cancellation and the carefully scoped selector calibration.

