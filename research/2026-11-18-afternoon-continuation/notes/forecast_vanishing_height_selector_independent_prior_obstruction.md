# ZHS30 — Vanishing height oscillations with an order-one selector current

**18 November 2026, version 2. Status: proved auxiliary snapshot counter-calibration;
independent audit requested.** At one physical time, the prescribed smooth
selector can retain full row contrast while the normalized actual height
oscillation, material work, and height clock tend to zero. Original prior
densities with an independent, fixed velocity oscillation then produce a
strictly negative complete native current on an entire common age band.

The construction has a single bounded smooth field, an exact original
comparison-equation time jet, complementary own heights, a common folded
row on every used edge, finite Euclidean probability priors, and all true
stable receivers. It also survives the actual small RPG seed. Sending
heights in units of the exponential scale can be made arbitrarily small.

**This is not a population evolved from the prescribed initial anchors,
a full-future solution, or a target counterexample.** It rules out the
static repair that tries to pay all adverse even-dual curvature by small
sending height plus the unspent actual height clock alone.

Sources: FOS30 v2 \`351964023851c6467663191f91c52c91f5a537a5\`,
independent review \`3695a2078674756033728861d2d979bcb93d1260\`;
MNO30 \`f829a1083cbd88952fd6c35e2e6d4f5fc8a480b2\`;
BRC30 \`f2da30cf0097c690ce01baa98dffab6768c9531a\`;
BGC30 \`20eff04ead412fc54526e35997dee7034c9e6a5c\`.
The independent-prior/micro-height test was identified independently
by /root and /root/forecast_energy.

## 1. Full stable conventions and fixed parameters

Work in one velocity dimension. Let \(0<\sigma<2\), and set
\[
 L_\sigma f(v)=\frac12\int_{\mathbb R}\delta_w^2f(v)
                                  |w|^{-1-\sigma}dw,\qquad
 L_\sigma\cos v=-c_\sigma\cos v .
\]
Thus
\[
 A_{\cos}(v)=2c_\sigma|\cos v|,\qquad
 \int A_{\cos}\,dm=4c_\sigma/\pi,\qquad dm=dv/(2\pi).
 \tag{1}
\]
Every periodic function is evaluated on the whole real mark line.

Fix \(p=1/4\), \(\omega_0=1-p,\omega_1=p\), and for definiteness
\(\lambda=1,\Lambda=4\). Put \(m_0=(\Lambda+\lambda)/2\) and
\(\Delta=\Lambda-\lambda\). No contrast parameter tends to infinity.

The ORIGINAL probability priors on the velocity circle are
\[
 \rho_0(v)=1,\qquad \rho_1(v)=1+b\cos v,\qquad 0<b<1/2.
 \tag{2}
\]
The small number \(b\) is fixed independently of alpha and of the
height oscillation. This is the new distinction from FOS/MNO.

Choose
\[
 f_0(v)=-1-\cos v,\qquad f_1(v)=\cos v-1,
\]
and actual own heights, with common exponential scale \(\delta=c\alpha\),
\[
 Y_i=G\alpha-\alpha^2J f_i,\qquad
 g_i=e^{-Y_i/(c\alpha)}
     =g_*e^{t_\alpha f_i},\quad
 g_*=e^{-G/c},\quad t_\alpha=\alpha J/c.
 \tag{3}
\]
Here \(G,c,J\) are fixed before \(\alpha\downarrow0\).
In particular the sending and receiving heights are nonnegative,
\(g_i\to g_*\) in every fixed periodic \(C^k\) norm, and the original
density contrast in (2) persists.

## 2. Exact smooth selector and original comparison clock

Let \(r_0(w)=\min(w^2,1)\), and let \(\psi\) be smooth and odd, with
\[
 |\psi|\le1,\quad s\psi(s)\ge0,\quad |s|-s\psi(s)\le C.
\]
For the periodic calculation define
\[
 \Psi_J(v,w)=
       \psi\!\left(J\delta_w^2\cos v/r_0(w)\right),
\]
\[
 q_0=m_0-\frac{\Lambda}{2}\Psi_J,\qquad
 q_1=m_0+\frac{\Lambda}{2}\Psi_J,\qquad
 k^*=m_0+\frac{\Delta}{2}\Psi_J .
 \tag{4}
\]
The original comparison row satisfies \(\lambda\le k^*\le\Lambda\);
the selected rows have the standard bounds
\(\lambda/2\le q_i\le\Lambda+\lambda/2\).
All rows are even in \(w\).

Prescribe the exact original material jets
\[
 TY_i=-L_{k^*}Y_i.
 \tag{5}
\]
Their selected-law drifts are \(-K_i\), where
\[
 \begin{split}
 K_0&=\frac{2\Lambda-\lambda}{4}\alpha^2J
       \int\delta_w^2\cos v\,\Psi_J(v,w)\,\nu(dw),\\
 K_1&=\frac{\lambda}{4}\alpha^2J
       \int\delta_w^2\cos v\,\Psi_J(v,w)\,\nu(dw).
 \end{split}                                                   \tag{6}
\]
These are exactly nonnegative, not only asymptotically nonnegative.
They obey the original coercivity inequality
\(K_i\ge(\lambda/4)A_W-C\alpha^2\) once embedded below.
The usual deterministic source subtraction can pay the \(C\alpha^2\)
relaxation if desired. Its normalized contribution is \(O(\alpha)\).

At each fixed \(J\), both the actual normalized clock \(K_i/\delta\)
and the material contribution \(TY_i/\delta\) are \(O(t_\alpha)\).
No step replaces the true row by a freely chosen color rate.

## 3. Exact complete current and its limiting coefficient

Let \(P_s\) be Gaussian convolution of variance \(s\), with
\(s\in[s_-,s_+]\subset(0,\infty)\). Define the ACTUAL quantities
\[
 Q_i=P_s(\rho_i g_i),\quad F=Q_0^{1-p}Q_1^p,\quad
 b_i=F/Q_i,\quad C_i=P_sb_i .
 \tag{7}
\]
All periodic duals and their fixed derivatives are bounded.

The complete native current, including its true height tangent and
the clock (6), is equivalently
\[
 {\cal N}_\alpha(s)
 =\sum_i\omega_i\int\rho_i
   \left[L_{q_i}(g_iC_i)+g_iC_i\,T\log g_i\right]dm .
 \tag{8}
\]
Indeed the true jump term subtracts
\(g_iC_i L_{q_i}\log g_i\), while
\(K_i/\delta=L_{q_i}\log g_i+T\log g_i\).
Thus (8) is one full finite current, with no subtraction of divergent
terms.

Since \(T\log g_i=-t_\alpha L_{k^*}f_i\), at each fixed \(J\),
\[
 \frac{{\cal N}_\alpha(s)}{g_*}
 \longrightarrow
 \sum_i\omega_i\int\rho_i L_{q_i}C_i^0\,dm
                    \quad(\alpha\downarrow0).
 \tag{9}
\]
The convergence is uniform on the age band and in the complete stable
integral: paired small marks are bounded by \(Cw^2\), and large marks
by a constant.

At this limit
\[
 Q_0^0=1,\qquad Q_1^0=1+b e^{-s/2}\cos v.
\]
The two Gaussian convolutions give
\[
 C_0^0=1+p b e^{-s}\cos v+O_{C^2}(b^2),\qquad
 C_1^0=1-(1-p)b e^{-s}\cos v+O_{C^2}(b^2).
 \tag{10}
\]
The errors are uniform on the age band.

Because \(q_0+q_1=2m_0\), define
\[
 A_J:=\int L_{q_1}\cos v\,dm
 =\frac{\Lambda}{4}\int dm\int
       \delta_w^2\cos v\,\Psi_J(v,w)\nu(dw)\ge0.
\]
Then
\[
 \int L_{q_0}\cos\,dm=-A_J,\qquad
 A_J\longrightarrow\Lambda c_\sigma/\pi
                          \quad(J\to\infty).
 \tag{11}
\]
Dominated convergence here uses
\(|\delta_w^2\cos|\le C\min(w^2,1)\); the null sets of the sign
limit cause no problem.

Combining (2), (9), (10), and (11) gives the exact leading coefficient
\[
 \boxed{\quad
 \lim_{\alpha\downarrow0}
       \frac{{\cal N}_\alpha(s)}{g_*}
 =-2p(1-p)A_J\,b e^{-s}+O(b^2).
 \quad}                                                       \tag{12}
\]
The \(O(b^2)\) bound is uniform in \(J\), since only the row upper bound
is used. Choose \(b>0\) small, then \(J\) large. The right side is
strictly negative uniformly on \([s_-,s_+]\), while
\[
 \sum_i\omega_i\int\rho_i g_iC_i K_i/\delta\,dm
                         \longrightarrow0.
 \tag{13}
\]
The risk tends to \(g_*[1+O(b^2)]\), so it stays of order \(g_*\).
The nonnegative actual Gaussian copy cannot repair the sign of
\({\cal N}-{\cal D}_G\).

## 4. A single bounded field, exact time jet, and arbitrarily low heights

Use the spatial plateaus \(\chi,A_0,A_1\) from FOS: smooth one-periodic
\(\chi\in[0,1]\), with \(A_i\ge0\) of period mean one supported strictly
inside the flat set \(\chi=i\). Put \(\epsilon=\kappa^{-3}\), and set
\[
 W_{\alpha,\kappa}(x,v)
 =G_\kappa\alpha+\alpha^2J[1+\cos(\kappa v)]
       +\chi(x/\epsilon)[1-2G_\kappa\alpha-2\alpha^2J].
 \tag{14}
\]
On the tag-0 plateau \(Y_0=W=G_\kappa\alpha-\alpha^2Jf_0(\kappa v)\).
On the tag-1 plateau \(Y_1=1-W
 =G_\kappa\alpha-\alpha^2Jf_1(\kappa v)\).
Globally \(Y_0+Y_1=1\), and for sufficiently small alpha
\(G_\kappa\alpha\le W\le1-G_\kappa\alpha\).

A useful exact simplification is
\[
 \delta_w^2W=\alpha^2J\,\delta_{\kappa w}^2\cos(\kappa v),
 \tag{15}
\]
independent of the spatial stripe. Define the genuine global rows
\[
 q_i=m_0-e_i\frac{\Lambda}{2}
      \psi\!\left(\frac{\delta_w^2W}{\alpha^2r_0(w)}\right),
 \quad k^*=m_0+\frac{\Delta}{2}
      \psi\!\left(\frac{\delta_w^2W}{\alpha^2r_0(w)}\right),
 \quad e_i=1-2i .
 \tag{16}
\]
After the mark change \(z=\kappa w\), their smooth selector is
\[
 \psi\!\left(J\delta_z^2\cos(\kappa v)/r_0(z/\kappa)\right).
\]
The denominator is \(r_0(z/\kappa)\), not \(r_0(z)\).
At each fixed \(\kappa\), its \(J\to\infty\) limit is the same sign
row as in (11). The order of limits in Section 5 uses precisely this
fact and does not assert a scale-invariant smooth selector.
The same original comparison field works for both tags. Set
\[
 TW=-L_{k^*}W
 \tag{17}
\]
at the chosen physical time. Formula (6), with the rescaled cosine,
is then the exact own-height clock on both populations. In particular
\[
 \|TW\|_\infty+\|A_W\|_\infty+\|K_i\|_\infty
                  \le C\alpha^2J\kappa^\sigma .
 \tag{18}
\]
A free-flight extension as in FOS realizes (17) by a smooth bounded
classical time jet. It does not assert the equation on a future strip.

For fixed \(\kappa,J\), taking alpha small makes the velocity Lipschitz
part harmless. The spatial Lipschitz bound is \(O(\epsilon^{-1})\).
Exactly the interpolation argument in FOS gives the global upper
kinetic modulus
\[
 |W(z)-W(z')|\le d_{\rm kin}(z,z')^\alpha
\]
with \(G_\kappa=O(\log\kappa)\), chosen independently of \(c,J\).
No specified exact-anchor contact is asserted.

Given any prescribed \(a_{\rm low}>0\), choose \(c\) after \(\kappa\)
so that \(G_\kappa/(3c)<a_{\rm low}/2\), and then alpha small. At
EVERY actual sender and EVERY velocity receiver from its plateau,
\[
 \frac{Y_i}{3c\alpha}
   \le\frac{G_\kappa+2\alpha J}{3c}<a_{\rm low}.
 \tag{19}
\]
This is precisely BRC's lower-boundary parameter for the exponential
weight. Its nonzero background \(G_\kappa/c\) is retained; it is
made small by a declared temperature choice, not mistaken for
an \(O(\alpha^2)\) height.

No phase barrier is needed for this bounded-height snapshot. The
whole true height is already nonnegative, the original priors below
are integrable, and all receiving weights are bounded. A TLB barrier
could be added as in FOS, but is not used to claim (19).

## 5. Finite Euclidean priors and all-mark passage

Take a positive smooth product Student probability density \(\rho\),
with bounded logarithmic derivatives of fixed orders. Set
\[
 d\mu_0=Z_0^{-1}\rho(x,v)A_0(x/\epsilon)\,dx\,dv,\qquad
 d\mu_1=Z_1^{-1}\rho(x,v)A_1(x/\epsilon)
                      [1+b\cos(\kappa v)]\,dx\,dv.
 \tag{20}
\]
They have mass one, disjoint spatial supports, and \(Z_i\to1\).
Every velocity receiver stays on the same plateau, so the heights
and rows used in Sections 2–4 are the true ones at every mark size.

For \(r\in[1,2]\), choose compatible covariance
\(2\theta_\kappa\Gamma_r\), with
\[
 \theta_\kappa=\frac1{\sigma\,2^{2/\sigma}\kappa^2}.
\]
The rescaled velocity variance is
\(s(r)=r^{2/\sigma}/2^{2/\sigma}\in[2^{-2/\sigma},1]\).
The full covariance in free coordinates is comparable to
\(\kappa^{-2}I\) uniformly on this band.

FOS's global ratio proof applies with the positive periodic factors
\(\rho_i e^{t_\alpha f_i}\). Their upper/lower bounds and their first
two derivatives are uniform for \(0\le t_\alpha\le1\).
The periodic-primitive estimate for the spatial stripes costs
\(O(\epsilon\kappa)\); the log-Lipschitz Student envelope costs
\(O(\kappa^{-1})\). Thus the actual observed ratios and backprojected
duals converge uniformly over ALL outputs, with two rescaled velocity
derivatives, to those in (7). In particular the actual duals stay
globally bounded above and below by positive constants. There is no
Gaussian infinite-incoming-current issue.

Rescale the entire stable mark line by \(z=\kappa w\).
The complete paired current is dominated, after division by
\(g_*\kappa^\sigma\), by
\[
 C[\min(z^2,1)]\,|z|^{-1-\sigma}.
 \tag{21}
\]
Small marks use the two rescaled derivatives; large marks use bounded
true receiving weights, bounded duals, and bounded height increments.
The normalized clock and material terms satisfy the same bound and
are \(O(t_\alpha)\). Thus every mark is retained.

One rigorous order of choices is:
fix the structural tuple and small \(b\); choose \(\kappa\) large for
the ideal sign-row Euclidean limit; choose \(c\) for (19); choose
\(J\) large at that fixed \(\kappa\) to approximate the sign row;
finally choose alpha sufficiently small at fixed
\(\kappa,c,J\). The smooth-selector approximation is dominated by
(21) and is uniform on the compact age band. No convergence rate in
\(J\) is assumed. The exact current consequently satisfies
\[
 \boxed{\quad
 {\cal N}_{\alpha,\kappa}(r)
       \le-c_* b\kappa^\sigma E_{\alpha,\kappa}(r)
                    \quad(1\le r\le2),
 \quad}                                                       \tag{22}
\]
while \(E_{\alpha,\kappa}\asymp g_*\), and its total normalized
height-clock contribution divided by \(g_*\kappa^\sigma\) tends to
zero as alpha tends to zero. The constant \(c_*>0\) is independent
of alpha. Taking \(c\) larger does not destroy the leading ratio in
(22), because the limiting \(g_*\) is a common homogeneous factor.

## 6. Actual RPG seed and common folded row

At fixed chosen \(\kappa,c,J,\alpha\), convolve both actual Gaussian
observations by the SAME RPG accumulated-seed law. The global
pure-Gaussian inequalities \(cQ_0\le Q_1\le CQ_0\) are preserved by
that positive convolution. Relative derivative bounds are preserved
as well, and the actual seed tends to zero in probability uniformly
on the fixed age band. The actual backprojections therefore converge
locally in \(C^2\), with uniform global derivative bounds.
The full-mark bound (21) is independent of the small seed amplitude.
Dominated convergence preserves (22) for sufficiently small positive
seed amplitude. This is the genuine observation kernel, with no
replacement of its receiving tails. Its Gaussian copy is nonnegative;
the signed accumulated-seed defect tends to zero as in RSD/FOS.

On every used plateau and every true velocity receiver,
\(H_{\rm fold}=\min(W,1-W)=Y_i\). Therefore the single common folded
selector
\[
 q_{\rm fold}=m_0-\frac{\Lambda}{2}
       \psi(\delta_w^2H_{\rm fold}/[\alpha^2r_0(w)])
\]
equals the selected \(q_i\) in (16) on every used edge. The material
trace and height clock agree there as well. A smooth concave fold
equal to the exact fold on these two separated plateau ranges leaves
all these values unchanged.

## 7. Precise implication and missing actual-time hypotheses

For fixed \(c\) chosen as in (19), the normalized sending-height
parameter can be as small as desired, while the actual normalized
height oscillations and positive curvature clocks tend to zero.
Nevertheless the complete current has the strictly negative
moderate-risk value (22) throughout a common age band. The negative
even-dual-curvature contribution in BGC cannot therefore be paid
statically from those two pieces alone.

The original phase priors in (20) are deliberately prescribed at one
time. The construction does not prove that they arise from the
repository's initial anchor ensembles under this field and selector,
does not impose exact two-anchor saturation, and does not extend
the equation and sharp modulus through the required future strip.
Actual physical-time transport can move paths out of the plateaus.
Those genuine evolution constraints remain available to the target
proof and to the conditional OMC/EHC routes.

## Version record

Version 1 is \`8aa339098c801114ad64aa00cfa5b416fbe9d5da\`.
Version 2 makes the rescaled smooth-selector denominator in Section 4
explicit, following /root/communication's audit. The ordered sign limit,
current coefficient, and all other conclusions are unchanged.
