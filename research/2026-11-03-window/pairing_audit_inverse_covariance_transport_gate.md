# Independent audit of covariance inversion and the live transport gate

Date: 2026-11-03. Auditor: /root/intrinsic_pairing.
Candidate read completely:
\`communication_inverse_covariance_profile_transport_gate.md\`,
Git blob \`b5af91a03064fb72611d299eb348315645d6396e\`.

Verdict: **NO_GAP_FOUND in the stated exact scope.**
The live-square diagnostic uses the original constant full stable row
and the genuine receiving-ball predictor. It does not refute a bound
special to the Bayes posterior or to the normalized two-anchor family.

Supporting versions read/reconstructed:

- NPE, \`pairing_selected_output_inverse_covariance.md\`,
  \`9005fc548032506f1174921393f8c27a690c06a6\`.
- NPF, \`pairing_natural_scale_observed_covariance_floor.md\`,
  \`2f3fe17c8d1cc49384ed7af5d26b5012b341344f\`.
- SPR, \`../2026-11-02-evening/covariance_spatial_predictor_current.md\`,
  \`f9e84092138cfd6075a62fc90b8aabc78c9c1ea6\`, read completely.
- SFT, \`../2026-11-02-evening/copy_spatial_flux_refitting_and_true_faces.md\`,
  \`7d7a4973148fe61a89157ea6101c4cb293aac211\`, read completely.

## AQT1. Regression and the exact inverse-moment exponent

For fixed observed \(Q=y\), decompose
\(V=m(y)+(V-m(y))\). The centered conditional cross term vanishes,
so
\[
 E[(\partial_t\phi+V\cdot\nabla\phi)^2\mid Q=y]
  =(\partial_t\phi+m\cdot\nabla\phi)^2
                 +\nabla\phi^T\Sigma\nabla\phi.
\]
This gives a lower bound by \(\zeta|\nabla\phi|^2\).
For \(r=2q/(1+q)\), Hölder exponents \(2/r\) and
\(2/(2-r)=1+q\) give
\[
 \|\nabla\phi\|_{L^r(\rho)}
 \le \bigl(\int\rho\zeta|\nabla\phi|^2\bigr)^{1/2}
      \bigl(\int\rho\zeta^{-q}\bigr)^{1/(2q)}.
\]
NPE's inverse estimate has exponent \(2q/(1+\sigma)\), hence
the resulting loss is precisely \(\ell^{-1/(1+\sigma)}\),
or \(h^{-1/\sigma}\) at \(\ell=h^{1+1/\sigma}\).
The candidate correctly calls \(r<1\) a quasi-norm and makes no
Sobolev embedding claim. The physical \(V\) in this identity cannot
be silently replaced by a clipped readout.

## AQT2. The original martingale identity pays only a signed product

Independent noise is revealed initially and held fixed in physical
time. Thus \(Q_t=X_t+N_\ell\) is continuous with differential \(V_tdt\),
and the original profile remains a martingale in the enlarged
filtration. For \(e=M-\phi(t,Q_t)\), its quadratic variation is
exactly \([M]\). The stochastic product formula gives
\[
 E e_b^2-E e_a^2
  =E([M]_b-[M]_a)-2E\int_a^b eD_V\phi\,dt.
\]
Bounded stopping retains the actual endpoint values, including an exit
overshoot value of \(M\). This identity has no nonnegative
\(\int|D_V\phi|^2\) term. QTG does not promote its signed product
to such a square.

## AQT3. Direct check of the actual profile and receiver

For \(h=1-t\),
\[
 A_k(h)=\exp[-c_\sigma k^\sigma h^{1+\sigma}/(1+\sigma)].
\]
The time derivative of \(A_k(1-t)\) is
\(c_\sigma k^\sigma h^\sigma A_k(h)\). The time derivative of
\(k(x+hv)\) cancels the \(v\partial_x\) phase derivative. The original
symmetric stable generator applied to this cosine equals
\(-c_\sigma|kh|^\sigma\) times the cosine. These three terms give the
claimed backward equation exactly. The integrated-stable increment
formula independently gives the stated conditional expectation.

The profile lies in \([0,\varepsilon]\), so both its terminal
distance from \(I=0\) and its total bracket are at most
\(\varepsilon^2\). Its literal predictable receiving square is
the jump bracket and is no larger. No source trace is replaced.

SPR2's actual receiving predictor is precisely normalized Lebesgue
averaging of the clipped profile over the fixed receiver ball.
Clipping changes nothing here. Direct integration in receiver
velocity gives \(\operatorname{sinc}(kh)\cos(kx)\), including the
normalization factor. Thus QTG's predictor is SPR's genuine one.

## AQT4. Surviving-core estimate and the exact square

The event used for QTG8 can be realized with the original Poisson
random measure: choose one positive mark of fixed size in a fixed
early interval; exclude all other marks above a fixed small cutoff;
and control the independent smaller-mark martingale by its bracket.
The latter bracket is \(O(\eta^{2-\sigma})\), so the required
probability is strictly positive for small fixed cutoff \(\eta\).
The finite large-mark exclusion probability may be small, but is a
positive structural constant. Symmetric truncation has zero drift,
so this event leaves the actual velocity in a fixed positive
interval after the selected jump. It gives a uniform positive
surviving second moment for \(1/2\le t\le1\) without a moment of
the unstopped stable tail.

The genuine stopping event depends only on the velocity path.
Conditioning on that full path and on the independent spatial noise
still leaves \(Q_t\) uniform modulo \(2\pi\), by the independent
uniform \(X_0\). With integer \(k\), sine and cosine squares have
mean \(1/2\), and their product has mean zero. Therefore
\[
 E[1_{t<\tau_R}|D_Vq_k(t,Q_t)|^2]
  =\frac{\varepsilon^2}{8}
       \{(a_k')^2P(t<\tau_R)
         +k^2a_k^2E[V_t^21_{t<\tau_R}]\}.
\]
On \(0\le h\le c_0/k\), the sinc factor is uniformly positive and
the exponent in \(A_k\) is \(O(1/k)\). Integrating the second term
over this interval proves \(c\varepsilon^2k\).
The interval has fixed positive physical age even as its length
shrinks. Both original profile and predictor remain in
\([0,\varepsilon]\) at every true stopped face, so the signed
cross-work remains \(O(\varepsilon^2)\).

The candidate explicitly distinguishes evaluation of a fixed test
at \(Q_t\) from convolution or Bayes refitting. The posterior of the
one-color label \(I=0\) is constant, and no claim to the contrary is
used.

## AQT5. Convolution, modulus, and limitations

Convolution multiplies the only nonconstant Fourier mode by
\(e^{-b(\ell k)^\sigma}\). Squaring the live derivative therefore
gives exactly the factor \(e^{-2b(\ell k)^\sigma}\).
Fixed \(\ell\) suppresses high \(k\), while \(\ell=\theta/k\)
retains a lower bound \(c_\theta\varepsilon^2/\ell\). QTG does not
claim fixed-scale amplification.

For the same-time kinetic metric, spatial increments give
\(C\varepsilon k^{\alpha/(1+\sigma)}\).
Velocity increments give
\[
 C\varepsilon\sup_{h\ge0}
     e^{-c k^\sigma h^{1+\sigma}}(kh)^\alpha
 \le C_\sigma\varepsilon k^{\alpha/(1+\sigma)}.
\]
The elementary maximum is uniform for \(0<\alpha\le1\).
Thus the choice \(\varepsilon=\alpha\), \(k\asymp e^{1/\alpha}\)
does meet the displayed weak same-time modulus for small \(\alpha\),
while the live square grows and all fidelity budgets vanish.
Its oscillation amplitude also vanishes; it is not a normalized
two-anchor profile.

Finally, SFT's already paid unsmoothed color/velocity flux is
different from its unpaid coarse spatial covariance. QTG preserves
that distinction and every true face. The new diagnostic blocks
a generic live-square inference from fidelity, bracket and the weak
modulus. It leaves posterior-specific or signed two-anchor mechanisms
open exactly as stated.
