# An averaged plane-variation ledger from genuine refractory jump sampling

**APV31 v1, 18 November 2026.** Author: /root/communication.
Status: new actual-source inequality and conditional covariance-tail
criterion; independent audit requested. It replaces the uniform
future-plane modulus in JEP/TGE by an explicitly measured variation
along disjoint actual post-mark intervals. The necessary bound for
the unrestricted native family is not proved.

Exact inherited inputs: JEP30 v2
\`ee2cc5575d57d705d54e0a8999ab05e560e390d3\`, TGE30 v2
\`8df689d6506d6a3af9e0d34f9d4d87c1bf14427e\`, and PWI
\`1d762b3b0f152ea96e8d4ef8a0125599f144223c\`, all read in full.
The only stochastic estimate imported in the proof is their elementary
conditional upper-row maximal bound. No density, plane regularity,
or Markov selection is assumed.

## 1. Actual law and the measurable source plane

Let \((X,V)\) be an actual conservative \(d\)-dimensional kinetic law
on \([0,H]\), with \(X'=V\), càdlàg \(V\), no continuous velocity
martingale, zero symmetric-truncation drift, and original predictable
even density
\[
 q_t(w)|w|^{-d-\sigma}\,dw\,dt,\qquad
 0<\lambda\le q_t(w)\le\Lambda,\quad0<\sigma<2.                \tag{1}
\]
Let \(K\) be compactly contained in the time interior.
Let \(n,c\) be arbitrary Borel fields on \(K\), with \(|n|=1\),
and let \(J_t\in[0,1]\) be an arbitrary actual predictable live weight.
Write, with left velocity at actual mark sources,
\[
 G_\varepsilon(t)=
 1_K(t,X_t)1_{\{|V_{t-}|\le M\}}
 1_{\{|n(t,X_t)\cdot V_{t-}-c(t,X_t)|\le\varepsilon\}},
 \qquad
 g_\varepsilon^J=E\int_0^H J_tG_\varepsilon(t)\,dt.            \tag{2}
\]
The fields can be extended Borel-measurably elsewhere. This extension
will not be used when a plane is evaluated. At ordinary times either
left or right velocity gives the same occupation.

Choose \(0<a=32\varepsilon<R\le1\).
Fix \(0<\delta<1\), and take a Borel duration \(h(r)>0\) on
\([a,R]\) satisfying
\[
 h(r)\le c_\delta r^\sigma,\qquad
 c_\delta\le {\delta\over C_{d,\sigma}\Lambda},\qquad
 \sup_{a\le r\le R}h(r)
     <\operatorname{dist}(\pi_tK,\{0,H\}).                    \tag{3}
\]
The constant is chosen so that after every actual mark \(T\)
of size \(r\),
\[
 P(Q_T^c\mid\mathcal F_T)\le\delta,\qquad
 Q_T=\{\sup_{0\le u\le h(r)}
                   |V_{T+u}-V_T|\le r/8\}.                  \tag{4}
\]
This is the original continuation, including every small and large
jump; it is not a future-conditioned row.

Put
\[
 D_h(a,R)=\int_a^R h(r)r^{-1-\sigma}\,dr,\qquad
 \kappa_d=\mathcal H^{d-1}
    \{\theta\in S^{d-1}:|e_1\cdot\theta|\ge1/2\}>0.           \tag{5}
\]

## 2. A real source protocol with disjoint blocks by construction

Initially the experiment is idle. At the next actual jump while idle,
select it if its sender satisfies \(G_\varepsilon=1\), its size is
in \([a,R]\), and
\[
                  |n(T,X_T)\cdot\Delta V_T|
                                    \ge|\Delta V_T|/2.      \tag{6}
\]
Also use an independent coin with acceptance probability \(J_T\).
An unaccepted mark changes neither the original law nor this search.

After a selected mark \(T\), declare the experiment busy on
\((T,T+h(r)]\), \(r=|\Delta V_T|\), then resume the idle search.
All physical jumps during a busy block remain in the law. They simply
do not start new blocks. Denote the selected marks by \(T_k\), their
radii by \(r_k\), and the idle indicator by \(I_t\).
The finite annular upper intensity gives a well-defined finite
selection on the horizon. The idle gate is predictable, up to
irrelevant endpoint choices. Every block remains inside the actual
horizon because of (3).

The blocks are disjoint pathwise, regardless of whether they are
quiet or how the plane field behaves. Write
\[
                  L=E\sum_k h(r_k)\le H.                   \tag{7}
\]
Compensation for the original selected marks gives exactly
\[
 L=E\int_0^H I_tJ_tG_\varepsilon(t)
    \int_{\substack{a\le|w|\le R\\
                    |n(t,X_t)\cdot w|\ge|w|/2}}
       h(|w|)q_t(w)|w|^{-d-\sigma}\,dw\,dt.
\]
The angular lower bound therefore yields
\[
 E\int_0^H I_tJ_tG_\varepsilon(t)\,dt
                    \le {L\over\lambda\kappa_dD_h(a,R)}.  \tag{8}
\]
No future success event has been placed into this compensator.

## 3. Busy tube occupation forces an actual plane change

At a selected sender let
\[
       n_k=n(T_k,X_{T_k}),\qquad c_k=c(T_k,X_{T_k}).
\]
At a later ordinary point \(s\) in this block that belongs to the
original tube, define the plane-equation mismatch at its **actual**
velocity by
\[
 \mathfrak m_k(s)=
 \left|
   [n(s,X_s)-n_k]\cdot V_s-[c(s,X_s)-c_k]
 \right|.                                                   \tag{9}
\]
Both evaluated base points belong to \(K\).
The mismatch is not a comparison under an independent product of
two occupation measures.

On \(Q_{T_k}\), transversality (6) and the source tube error give
\[
 |n_k\cdot V_s-c_k|
       \ge r_k/2-r_k/8-\varepsilon.
\]
If also \(G_\varepsilon(s)=1\), its current plane equation is at most
\(\varepsilon\) in magnitude. Since \(r_k\ge32\varepsilon\),
\[
             \mathfrak m_k(s)
               \ge3r_k/8-2\varepsilon
               \ge5r_k/16>r_k/4.                           \tag{10}
\]
This uses only the actual source and actual future velocity.

Define the finite averaged mismatch cost
\[
 \mathcal M=
 E\sum_k\int_{T_k}^{T_k+h(r_k)}
      J_sG_\varepsilon(s)
           1_{\{\mathfrak m_k(s)\ge r_k/4\}}\,ds.             \tag{11}
\]
The intervals in (11) are disjoint, so \(\mathcal M\le g_\varepsilon^J\le H\).
There is no scale-multiplicity factor in this cost.

The total live tube occupation during busy blocks is bounded by
\[
 E\sum_k h(r_k)1_{Q_{T_k}^c}+\mathcal M
                           \le\delta L+\mathcal M.          \tag{12}
\]
For the last inequality, condition separately at each genuine selected
mark and use (4). The mark-dependent length is known there.
No conditioning of a generator on the future quiet event occurs.

Adding idle and busy contributions proves the exact inequality
\[
 \boxed{\quad
 g_\varepsilon^J
 \le {L\over\lambda\kappa_dD_h(32\varepsilon,R)}
                  +\delta L+\mathcal M
 \le {H\over\lambda\kappa_dD_h(32\varepsilon,R)}
                  +\delta H+\mathcal M .
 \quad}                                                       \tag{13}
\]

For \(h(r)=c_\delta r^\sigma\), after reducing \(R\) for the time
buffer,
\[
 g_\varepsilon^J
 \le {H\over\lambda\kappa_dc_\delta
                       \log(R/(32\varepsilon))}
                  +\delta H+\mathcal M.                    \tag{14}
\]
Thus a positive limiting near-plane population must pay a positive
amount of actual plane change, even if its fields have no pointwise
modulus and even if arbitrary plane oscillations elsewhere are present.

## 4. A finite averaged seminorm is an available sufficient payment

For any \(p>0\), the mismatch term is bounded by
\[
 \mathcal M\le\mathcal V_p:=
 E\sum_k\int_{T_k}^{T_k+h(r_k)}
  J_sG_\varepsilon(s)
   \min\!\left\{1,
          \left({4\mathfrak m_k(s)\over r_k}\right)^p
       \right\}\,ds.                                      \tag{15}
\]
Only its behavior when \(\mathfrak m_k(s)<r_k/4\) is a relaxation;
at and above the threshold the integrand is one.
On the measured current tube, \(|V_s|\le M\), so one may further
bound the mismatch by
\[
            M|n(s,X_s)-n_k|+|c(s,X_s)-c_k|.                 \tag{16}
\]

Equations (13)--(16) are an averaged replacement for JEP/TGE's
uniform future-plane modulus. They ask for a scale-normalized
variation only along the disjoint real source blocks and only
where the actual live population is again near the plane.
They do not ask for regularity on the complement of that population,
or for a supremum over all points in a geometric box.

The literal JEP/TGE modulus gives \(\mathcal M=0\) on every quiet
block. The present inequality remains meaningful when some such
blocks return to the tube, provided their measured mismatch occupation
can be paid. It deliberately retains the quiet-failure loss
\(\delta H\). One first fixes \(\delta\), obtains the logarithmic
gain by taking the tube width small, and only then decreases
\(\delta\).

## 5. Conditional covariance-tail criterion on the nearly degenerate population

Suppose a family of actual live occupations has bounded velocities
on \(K\), with conditional mean \(m(z)\) and covariance \(\Sigma(z)\).
Let \(n(z)\) be a measurable minimum-eigenvalue direction and
\(c(z)=n(z)\cdot m(z)\). For
\[
 E_\zeta=\{z\in K:\lambda_{\min}\Sigma(z)\le\zeta\},
 \qquad \varepsilon=\sqrt{2\zeta},
\]
replace the source/current live weight by
\[
                       J_t^\zeta=J_t1_{E_\zeta}(t,X_t).
\]
Conditional Chebyshev gives
\[
                 g_\varepsilon^{J^\zeta}
                           \ge\tfrac12\rho^J(E_\zeta).      \tag{17}
\]
Apply the protocol and its mismatch functional to precisely this
weight. Its later mismatch cost is paid only on \(E_\zeta\),
not on unrelated covariance-plane oscillations at nondegenerate
points. The original law still continues through every block.

A sufficient new averaged premise is the following: for every fixed
\(\delta>0\), these actual refractory protocols with
\(h(r)=c_\delta r^\sigma\) satisfy
\[
 \lim_{R\downarrow0}\ 
 \sup_{\rm family,\ 0<32\sqrt{2\zeta}<R}
        \mathcal M_{\zeta,\delta,R}=0.                     \tag{18}
\]
The same premise with \(\mathcal V_p\) in place of \(\mathcal M\)
is stronger and also sufficient. Formula (14) gives
\[
 \rho^J(E_\zeta)
 \le {2H\over\lambda\kappa_dc_\delta
                    \log(R/(32\sqrt{2\zeta}))}
              +2\delta H+2\mathcal M_{\zeta,\delta,R}.       \tag{19}
\]
Fix \(\delta\), then take \(R\) sufficiently small in (18), then
let \(\zeta\downarrow0\); finally decrease \(\delta\).
This proves a uniform minimum-covariance-eigenvalue tail tending
to zero. The determinant tail follows exactly as in TGE30.
PWI5 then supplies projected uniform integrability whenever its
uniform current-divergence premise holds for the live laws.

The premise (18) is not derived here. It is a precise
source-averaged target that is weaker in geometry than a uniform
material modulus and is focused on the nearly degenerate population.

## 6. What the current and Lusin information does not yet pay

PWI controls divergence of positive moment currents. It does not
by itself bound the variation (9) along these post-mark blocks.
NHC's divergence-free rough graph calibration already blocks a
general deduction of a critical spatial modulus from those currents.
CPO31 additionally blocks a uniform whole-field modulus even for
genuine smooth-shell approximations, though its vanishing thin time
layers do not directly violate the restricted criterion (18).

Ordinary Lusin continuity also gives no comparison between a
jump radius \(r\) and the modulus over its genuine quiet duration
\(c_\delta r^\sigma\). Replacing (9) by a two-point average under
\(\rho\otimes\rho\) would be invalid: actual source-to-future
pairs can charge sets negligible for that product. A hypothetical
bad-set estimate must be proved under the actual block measure
in (11), with its real source and current gates.

CFS31 separately shows that generic absolute continuity of a
time--velocity crossing flux cannot supply the missing estimate.
The remaining question is whether the original native field and
its paid jump/source variation control (11) or (15), or whether
another averaged covariance criterion avoids this mismatch entirely.
No such native payment or unrestricted Hölder conclusion is asserted.

