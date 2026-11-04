# Sharp confinement and a logarithmic separation budget for native contact paths

Date: 2026-11-04. Author: /root/core_response.
Abbreviation: SCL. Status: auxiliary theorem candidate; independent audit
requested. No unrestricted Hölder conclusion is claimed.

Inputs read in full: NCI, NED, NET, NPL, AHB, and DSC. The new point is
that the precise two-anchor range envelope permits confinement of size
\(O(\alpha)\) without losing the compactness of its active maxima.
A kinetic scaling of the confinement retains the logarithmic horizon
dependence. Sharp spatial Hölder control then turns the two NET
receiver budgets into an explicit integral of logarithmic separation.

Throughout \(p=1+\sigma\), \(0<\beta<\min(1,\sigma)\), and the native
backward convention is
\[
TW_n+L_{k_n}W_n=g_n,\qquad T=\partial_t+v\cdot\nabla_x.
\]
Both original rows and all literal receiving values are retained.

## SCL1. A horizon-scaled transport-invariant barrier

Fix \(H>0\), let
\[
L=2+H,\qquad r_v=L^{1/\sigma},\qquad r_x=L^{1+1/\sigma},
\]
and define
\[
\Psi_H(t,x,v)=
\left(1+\frac{|x-tv|^2}{r_x^2}+\frac{|v|^2}{r_v^2}\right)^{\beta/2}.
\tag{SCL1}
\]
Then \(T\Psi_H=0\). Moreover, uniformly in phase and in every allowed row,
\[
|L_k\Psi_H(t,x,v)|\le C/L,\qquad 0\le t\le H.
\tag{SCL2}
\]
Here and below structural constants may depend on the fixed
\(d,\sigma,\lambda,\Lambda,\beta\), but not on \(H,\alpha,n\).

For the proof, a velocity jump acts on the scaled transport coordinates
by
\[
w\longmapsto(-tw/r_x,w/r_v).
\]
Its Euclidean norm is \(a_t|w|\), with
\(a_t=(t^2/r_x^2+r_v^{-2})^{1/2}\le C L^{-1/\sigma}\).
The function \((1+|y|^2)^{\beta/2}\) has a globally bounded Hessian
and is globally \(\beta\)-Hölder. Its absolute paired stable integral
along any isometric \(d\)-dimensional subspace is uniformly bounded.
Changing the mark variable by \(a_t\) gives a factor \(a_t^\sigma\),
which proves SCL2. This sharper rescaling avoids a polynomial
horizon cost from an unscaled \(|x-tv|^2+|v|^2\) barrier.

Let \(A_H=1+\log L\). Assume
\[
0<\alpha\le\beta/2,\qquad \alpha A_H\le c_0,
\tag{SCL3}
\]
where one fixed \(c_0>0\) suffices. The exact AHB/STE two-anchor gauge
bound implies
\[
\operatorname{dist}(U_\alpha(t,x,v),[0,1])
\le C\alpha A_H+C\alpha\Psi_H(t,x,v).
\tag{SCL4}
\]
To check the horizon constants, put
\(R=(1+|x-tv|^2/r_x^2+|v|^2/r_v^2)^{1/2}\).
AHB's deterministic gauge satisfies
\[
R_{\rm gauge}\le C r_v R.
\]
Indeed \((H|v|)^{1/p}\le C(H^{1/\sigma}+|v|)\) and
\(|x-tv|^{1/p}/r_v=(|x-tv|/r_x)^{1/p}\le C R\).
The saved range bound is
\(C\alpha(1+\log R_{\rm gauge})R_{\rm gauge}^{\alpha}\).
The factor \(r_v^\alpha\) is bounded under SCL3. For \(R\ge1\),
\[
A_H R^\alpha
\le A_H+A_H\alpha(\log R)R^\alpha
\le A_H+C_\beta R^\beta,
\qquad
(\log R)R^\alpha\le C_\beta R^\beta.
\]
This proves SCL4 with a barrier coefficient independent of \(H\).

## SCL2. The native exterior and the initially coarse maximum bound

Choose one structural \(K\) larger than the coefficient of \(\Psi_H\)
in SCL4, and set
\[
F_n^+=W_n-K\alpha\Psi_H,\qquad
F_n^-=-W_n-K\alpha\Psi_H.
\tag{SCL5}
\]
Write the baseline values as \(m_+=1\), \(m_-=0\).

At each fixed \(\alpha,H\), use NCI's slow diagonal so that the local
uniform error is \(o(\alpha)\), the sharp seminorm excess is
\(o(\alpha)\), and the source norm is at most \(\alpha/L\).
On the expanding ball where \(W_n\) agrees with the native field and
is close to \(U_\alpha\), SCL4 gives
\[
F_n^i\le m_i+C\alpha A_H-\alpha\Psi_H.
\tag{SCL6}
\]
Outside that ball, NCI retains the original global bound
\(|W_n(z)|\le C_H(1+|z|)^\alpha\).
Since \(\Psi_H\ge c_H(1+|z|)^\beta\) and \(\beta>\alpha\),
a further slow diagonal makes
\[
(K-1)\alpha\Psi_H(z)\ge C_H(1+|z|)^\alpha
\]
throughout this exterior. Consequently SCL6 holds globally, including
all Borel far receiving values. This is a fixed-\(\alpha\) exterior
comparison; it does not assert an approximation rate uniform in
\(\alpha\).

Let \(M_n^i(t)=\sup_z F_n^i(t,z)\). The global bound attains the
supremum in a compact set. Before proving the sharper compactness below,
one can use a fixed reference phase and the local sharp range to get
\(M_n^i(t)\ge-C-C\alpha A_H\). Combined with SCL6, this confines the
active set to a ball whose radius may depend on \(\alpha,H\) but not
on large \(n\). Choose \(n\) so that this preliminary ball and each
fixed receiving margin lie inside the classical native source region.
Thus the maximum-envelope calculation can be used without presuming
the sharper conclusion.

The essential-source/Borel-tail passage is exactly NED2: use the
finite-radius Pucci upper bound, and control the exterior positive
part by the global maximum gap. No original-row value at a null-set
maximum is selected.

## SCL3. Uniform active compactness and an \(O(\alpha A_H)\) receiver budget

The original equation and SCL2 imply at every active point, at almost
every time,
\[
(M_n^i)'(t)\ge
\lambda\int_{|w|\le R_0}
 [M_n^i(t)-F_n^i(t,z+(0,w))]\nu(dw)-C\alpha/L,
\tag{SCL7}
\]
for every fixed available classical receiving radius \(R_0\).
In particular \((M_n^i)'\ge-C\alpha/L\).

The original high and low anchors lie in a fixed compact. At time zero
their native values are \(1+o(\alpha)\) and \(o(\alpha)\), respectively,
while \(\Psi_H\) at those points is bounded structurally. Therefore
\[
M_n^i(0)\ge m_i-C\alpha.
\]
Integration of the lower derivative bound gives
\[
M_n^i(t)\ge m_i-C\alpha,\qquad 0\le t\le H.
\tag{SCL8}
\]
Combining SCL8 with SCL6 at an active point gives
\[
\Psi_H(t,z)\le C A_H.
\tag{SCL9}
\]
The active compact is now independent of \(\alpha,n\).
Its physical sizes can be taken as
\[
|v|\le C r_v A_H^{1/\beta},\qquad
|x-tv|\le C r_x A_H^{1/\beta}.
\tag{SCL10}
\]
The initial coarse compact was used only to justify the calculation
leading to this refinement.

The upper bound SCL6 also gives
\[
M_n^i(H)-M_n^i(0)\le C\alpha A_H.
\tag{SCL11}
\]
Hence, for the supremum over all active contacts used in NED,
\[
\int_0^H
\sup_{z\in\mathcal A_n^i(t)}
 \fint_{|w|<h}[M_n^i(t)-F_n^i(t,z+(0,w))]\,dw\,dt
\le C h^\sigma\alpha A_H.
\tag{SCL12}
\]
For any fixed \(H,h\), this is \(O(\alpha)\), with the displayed
logarithmic horizon factor. It strengthens NED12's fixed-epsilon
sequential statement and does not move a contact estimate onto an
unrelated controlled law.

## SCL4. Availability of prescribed bounded velocity-center neighborhoods

DSC3.1 gives at each original anchor \((x_i,v_i)\) the weighted
receiving estimate
\[
\int |U_\alpha(0,x_i,u)-i-p_i\cdot(u-v_i)\chi(u-v_i)|
                  |u-v_i|^{-d-\sigma}\,du\le C\alpha,
\qquad |p_i|\le C\alpha.
\tag{SCL13}
\]
Here the high label is \(i=1\), the low label is \(i=0\); the reflected
native convention does not change this time-zero statement.

For any fixed desired center \(c\) and radius \(\delta>0\), let
\(R_c=2+|c|+\delta\). The stable weight on \(B_\delta(c)\) is at least
a structural multiple of \(R_c^{-d-\sigma}\), while
\(|(u-v_i)\chi(u-v_i)|\) is bounded. Thus
\[
\fint_{B_\delta(c)}|U_\alpha(0,x_i,u)-i|\,du
\le C\alpha E(c,\delta),\qquad
E(c,\delta)=1+\delta^{-d}R_c^{d+\sigma}.
\tag{SCL14}
\]
The estimate also holds for the native fields after their fixed-ball
uniform error is made \(o(\alpha)\). Therefore there is a center
\(c_i\in B_\delta(c)\) whose initial deficit has this bound.

This specifies the cost of choosing a desired neighborhood. It does
not assert that a prescribed individual velocity is pure. For a ball
whose radius is comparable to its distance/size, the cost is of
order \(1+R_c^\sigma\); for a tiny target neighborhood the factor
\(\delta^{-d}\) remains.

On such a selected center, SCL6 and the barrier value give
\[
M_n^i(0)-F_n^i(0,x_i,c_i)
\le C\alpha[A_H+E(c,\delta)].
\tag{SCL15}
\]
The barrier contribution is absorbed because
\((1+|c_i|/r_v)^\beta\le C E(c,\delta)\).

## SCL5. Quantitative NET paths

Take two selected centers \(c_0,c_1\) as above, and put
\[
E_*=E(\widehat c_0,\delta_0)+E(\widehat c_1,\delta_1),
\qquad
\mathcal A=C\alpha(A_H+E_*).
\tag{SCL16}
\]
Choose the constant large enough to dominate both initial deficits,
both maximum increments, and the integrated source costs.
Apply NET with
\[
B=\mathcal A H^{-2/\sigma}.
\tag{SCL17}
\]
Its selected polygon/relaxed-path construction gives, for each label,
a spatial curve \(X_i\) and an active-velocity probability measure
\(\mu_{i,t}\), with
\[
\dot X_i(t)=\int v\,\mu_{i,t}(dv),\qquad
|v-c_i|\le C H^{1/\sigma}
\quad\hbox{on the retained active support},
\tag{SCL18}
\]
and
\[
D_i(t)=M_n^i(t)-H_B^i(t,X_i(t),c_i)\le C\mathcal A,
\qquad
\int_0^H\int N_{i,R_0}(t,X_i(t),v)\,\mu_{i,t}(dv)\,dt
\le C\mathcal A.
\tag{SCL19}
\]
The constants in the discrete Bihari argument are structural. The
receiving radius in NET's essential-source passage is chosen at least
\(C H^{1/\sigma}\); the bound
\(D_i/B\le C H^{2/\sigma}\) makes it fixed independently of
\(\alpha,n\). This retains the corrected Borel-tail argument in NET.

Let
\[
R=C(1+|c_0|+|c_1|+H^{1/\sigma})
\tag{SCL20}
\]
be large enough that the winning velocities of both labels lie in
\(B_{R/2}\). The same absolute receiver ball \(K=B_R(0)\) is used for
both paths. Define its nonnegative mean deficits
\[
d_i(t)=\fint_K[M_n^i(t)-F_n^i(t,X_i(t),u)]\,du.
\]
For a winning velocity \(v\), enlarge the mark ball to radius \(2R\).
The nonnegative receiver gap on \(K\) is bounded by its integral over
that larger shifted ball. Even pairing gives
\[
d_i(t)\le C D_i(t)+C R^\sigma N_{i,2R}(t,X_i(t),v).
\]
Average over the active probability measure and integrate. Thus
\[
\int_0^H[d_0(t)+d_1(t)]\,dt
\le C\alpha(A_H+E_*)[H+R^\sigma].
\tag{SCL21}
\]
Choosing a common receiver ball at the velocity scale \(R\) removes an
unnecessary \(R^d\) loss. The remaining \(R^\sigma\) is the stable
weight cost.

## SCL6. A logarithmic spatial-separation integral

Use the same receiver \(u\) in the two profiles. SCL8 and the positive
barrier terms imply
\[
d_0(t)+d_1(t)
\ge 1-\fint_K[W_n(t,X_1(t),u)-W_n(t,X_0(t),u)]\,du-C\alpha.
\tag{SCL22}
\]
The native same-time sharp seminorm is \(1+\kappa_n\), where
\(\kappa_n=o(\alpha)\) on the chosen diagonal. Since the receiver
velocities agree, its gauge is precisely
\(|X_1-X_0|^{1/p}\). Hence
\[
[1-\min(1,|X_1-X_0|)^{\alpha/p}]_+
\le d_0+d_1+C\alpha+\kappa_n.
\tag{SCL23}
\]
This step uses the exact sharp modulus, not only boundedness.

The paths have uniform fixed-\(H\) speed bounds from SCL18. Pass along
a common subsequence of the native and then alpha limits so that they
converge uniformly to continuous paths \(\overline X_0,\overline X_1\).
For every positive separation, the left side of SCL23 divided by
\(\alpha\) converges to
\(p^{-1}\log^+(1/|\overline X_1-\overline X_0|)\).
At zero limiting separation its lower limit is infinite: if
\(a_\alpha=\log(1/|X_1-X_0|)\to\infty\), then
\(\alpha^{-1}(1-e^{-\alpha a_\alpha/p})\to\infty\).
Fatou's lemma and SCL21 yield
\[
\boxed{
\int_0^H\log^+\frac1{|\overline X_1(t)-\overline X_0(t)|}\,dt
\le
C\{(A_H+E_*)[H+R^\sigma]+H\}.
}
\tag{SCL24}
\]
The convention at zero separation is \(+\infty\).
In particular the limiting paths cannot coincide on a set of positive
time measure. More quantitatively,
\[
|\{t:|\overline X_1(t)-\overline X_0(t)|\le\delta\}|
\le
\frac{C\{(A_H+E_*)[H+R^\sigma]+H\}}{\log(1/\delta)}
\quad(0<\delta<1).
\tag{SCL25}
\]

## SCL7. What the quantitative estimate does and does not close

For a fixed horizon and bounded chosen center neighborhoods, all
constants in SCL24 are independent of alpha. This retains substantially
more information than a receiver error that is merely \(o(1)\).
A positive-duration meeting mechanism would now contradict the native
sharp family. A lower common occupation component for two parameterized
NET populations would likewise transfer the two \(O(\alpha)\) errors
to a common spatial set.

A single transversal collision does not contradict SCL24:
\(\int_{-\delta}^{\delta}\log(1/|t|)\,dt\) is finite. Nor does a short
near-collision interval automatically close the estimate. Restricting
an \(O(\alpha)\) budget to an interval of length \(\ell\) permits
pointwise deficits of order \(\alpha/\ell\), hence only a separation
scale \(\exp(-C/\ell)\). The ballistic center cost in SCL14 and the
stable receiver factor in SCL21 must remain when varying \(H\) or
the prescribed centers.

For \(H\ge1\) and centers of the intrinsic size \(H^{1/\sigma}\),
\(R^\sigma\) is of order \(H\); even if the initial center cost were
bounded, SCL24 permits a budget of order \(H(1+\log H)\).
Longer time alone therefore supplies no automatic improvement over
the logarithmic separation loss. This note does not claim a sustained
meeting theorem, a parameter Jacobian, or a finite-core occupation
transfer. Those are the remaining geometric obligations.
