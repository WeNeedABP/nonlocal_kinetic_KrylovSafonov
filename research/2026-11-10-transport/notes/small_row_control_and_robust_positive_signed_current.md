# The exact small-row control problem retains positive signed current

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **RPC**.
Status: frozen-prior control diagnostic; independent audit requested.
This is not a fixed-horizon native counterexample.

RRP (7978aef8a32b6a7c415db34ab3af4cb37647951b) gives genuine native
bounds on a structural open set of actual common rows. This note tests
a narrower possible use: choosing or randomizing that small perturbation
to make the instantaneous complete signed copy current coercive.
The answer is negative for this particular instantaneous use, even with
a common smooth folded-selector field at the frozen time. The future
all-controls native statement in RRP is not disproved.

## 1. Exact perturbation functional, with the negative square retained

Use one frozen physical velocity V=0, a literal bit I=I(X), and the
natural weight g(v)=epsilon_g <v>^(-1-sigma). Thus the receiving ratio
at this prior is ell(w)=<w>^(-1-sigma). Observe X+W_tau modulo 2 pi,
where W_tau is the full TBC tempered ballistic noise. All measures
on the circle use normalized Haar measure.

Let mu_i be the two initial spatial measures, P_i=mu_i*k_tau,
P=P_0+P_1, and u=P_1/P. The Brier functional is

\[
 {\cal R}(P_0,P_1)=\int P u(1-u),\qquad
 \varphi_0=u^2,\quad \varphi_1=(1-u)^2 .
 \tag{RPC1}
\]

These phi_i are its exact derivatives with respect to P_i.
For a common increment-even row perturbation b(x,w), |b|<=beta,
define

\[
 {\cal D}_i(x,w)=\frac12\int k_\tau(o-x)
       [\varphi_i(o+\tau w)+\varphi_i(o-\tau w)-2\varphi_i(o)]\,do .
 \tag{RPC2}
\]

In the TBC physical-backward/copy-forward convention the entire
signed current changes by EXACTLY

\[
 {\cal J}(q+b)-{\cal J}(q)
 =-\sum_i\int\mu_i(dx)\int b(x,w)\ell(w)
                       {\cal D}_i(x,w)\,\nu(dw).
 \tag{RPC3}
\]

This follows directly by differentiating RPC1 against the changed
physical generator. In particular it includes the change of the
negative physical square. The independent copy generator does not
change. Every velocity mark is retained.

Since I is a literal function of x, the infimum over all measurable
common even b with |b|<=beta is

\[
 \inf_b{\cal J}(q+b)
 ={\cal J}(q)-\beta\int\mu(dx)\int\ell(w)
                  |{\cal D}_{I(x)}(x,w)|\,\nu(dw).
 \tag{RPC4}
\]

The optimizer is b=beta sign(D_I), with an arbitrary value on its
zero set. D_I is even in w. At a fixed positive copy age, relative
copy scores give |D_i|<=C min(|w|^2,1), so this all-mark integral is
finite. Approximation on finite annuli, followed by integrable tail
removal, gives the same infimum in the continuous-in-phase subclass
when the initial data are smooth or the literal stripe interfaces
have zero initial mass. Therefore the measurable optimizer is not
being used as an unproved existence theorem for a rough path law.

If the bit is not a function of phase, the legal optimizer must use
the conditional phase average of D_I instead. Its improvement is
at most RPC4. A hidden tag cannot be inserted into the row.

## 2. A strict positive margin for the entire RRP radius

Take d=1, lambda=1, Lambda=3, beta=1/4. Fix a positive copy age tau
and a spatial density

\[
 \rho(x)=1+b_0\cos x,\qquad b_0=9/20 .
 \tag{RPC5}
\]

Write a_n for the positive TBC Fourier multipliers and
B=b_0 a_1. Use SFR's exact low-mode duty-cycle construction:
with

\[
 \psi(x)=-a_1^{-1}\cos x-B/2-[B/(2a_2)]\cos 2x,
 \qquad p_\varepsilon(x)=1/2+\varepsilon\psi(x)/\rho(x),
\]

the fractional colored measure rho p_epsilon, after the same copy,
has posterior u_*=1/2-epsilon cos x. Replace it by a literal binary
cell pattern as in SFR, choosing the cell mesh after epsilon so that
the true posterior satisfies

\[
 \|u-u_*\|_{C^2}\le\varepsilon^3 .
 \tag{RPC6}
\]

The same choice can be made at any one fixed finer copy age. The
density P=1+B cos x is unchanged when the original rho is retained.

Allow the unperturbed tag-conditioned ORIGINAL rows to depend on
w, with

\[
 q_i(w)=2+(2i-1)\Delta(w)/2,\qquad 0\le\Delta(w)\le3 .
 \tag{RPC7}
\]

They are implemented by the single common row q(x,0,w)=q_{I(x)}(w)
on the incoming stripe support. Let

\[
 \kappa=\int(1-\cos(\tau w))\ell(w)\nu(dw),\qquad
 K_\Delta=\int\Delta(w)(1-\cos(\tau w))\ell(w)\nu(dw).
 \tag{RPC8}
\]

The all-mark SFR calculation is linear in the row at each w and gives

\[
 {\cal J}(q)=\frac{b_0a_1}{4}K_\Delta\,\varepsilon
                     +O(\varepsilon^2).
 \tag{RPC9}
\]

The constants in the remainder depend on the fixed copy ages and
structural row bounds, not on the permitted perturbation b.

For the exact low mode, RPC1 gives

\[
 \varphi_i(o)=1/4+(2i-1)\varepsilon\cos o
                         +\varepsilon^2\cos^2o .
\]

Consequently

\[
 {\cal D}_i(x,w)
 =-(2i-1)\varepsilon a_1\cos x(1-\cos(\tau w))
       +O\!\left(\varepsilon^2\min(|w|^2,1)\right).
 \tag{RPC10}
\]

Since int rho |cos x|=2/pi, RPC4 yields the uniform lower bound

\[
 \inf_{|b|\le1/4}{\cal J}(q+b)
 \ge a_1\varepsilon
       \left[\frac{b_0}{4}K_\Delta-\frac{1}{2\pi}\kappa\right]
                         -C\varepsilon^2 .
 \tag{RPC11}
\]

For example, if K_Delta>=1.8 kappa, the bracket is at least
(0.2025-1/(2pi)) kappa>0. Thus every permitted perturbation has a
strictly positive complete current of order epsilon.

For constant q_0=1,q_1=3, K_Delta=2 kappa and the margin is even
larger. The exact threshold for that case at first order is
b_0>1/pi. This explains why making the posterior nearly fair does
not help: the physical square is quadratic in epsilon, while the
nonuniform common-density interaction is linear.

All fixed finite copy-refinement risk changes are O(epsilon^2),
as in SFR. Therefore minimizing over the entire RRP perturbation
ball still does not give a finite linear signed-current/refinement
bound for this frozen class.

## 3. Compatibility with one common smooth folded-selector field

The variable contrast in RPC7 permits the preceding strict margin
to be calibrated to CPB's exact smoothed selector at the frozen
time; no arbitrary coefficient unrelated to the field is needed.

Choose a fixed smooth even nonnegative phi_R equal to v^2 on
[-R,R], supported in [-2R,2R]. Take R>=1 sufficiently large that

\[
 \int_{|w|>R}(1-\cos(\tau w))\ell(w)\nu(dw)
                                      \le0.1\kappa .
 \tag{RPC12}
\]

Choose a smooth periodic stripe function B_N in [0,1] which is
identically i on the support of the incoming color i. To obtain it,
remove arbitrarily thin transition strips from the literal cell
prior and renormalize. At the fixed positive copy ages their removed
mass can be chosen o(epsilon^3); the posterior and total-density
errors in C2 are then o(epsilon^3). The estimates above, including
the strict margin, persist. Subsequent perturbations b remain
arbitrary within their stated bound.

For sufficiently small alpha let

\[
 W_0(x,v)=e_\alpha+A_\alpha B_N(x)
                   +\frac{\alpha^2}{\sqrt5}\phi_R(v),
 \qquad e_\alpha=(1-A_\alpha)/2 .
 \tag{RPC13}
\]

For example, with L>=max(2,Lip B_N), set
A_alpha=(2L)^(-alpha/(1+sigma)). Then the spatial
alpha/(1+sigma)-Holder seminorm is at most one. Once the already
chosen N,R are fixed, e_alpha is of order alpha, and
alpha^2 ||phi_R||_infty/sqrt5<e_alpha/2 for small alpha.
Thus W_0 stays in [0,1], and its fold is on the same side of 1/2
for every incoming stripe and every receiver velocity.

At V=0, I=i, CPB's exact selector with epsilon(0)=alpha^2 is

\[
 q(x,0,w)=2-\frac32\psi_0\!\left(
        \frac{(1-2i)2\phi_R(w)}{\sqrt5\,r(w)}\right),
 \quad
 \psi_0(z)=\frac{z}{\sqrt{1+z^2}},\quad r(w)=\min(w^2,1).
 \tag{RPC14}
\]

Hence RPC7 holds with

\[
 \Delta(w)=3\psi_0\!\left(
                 \frac{2\phi_R(w)}{\sqrt5\,r(w)}\right).
 \tag{RPC15}
\]

For 0<|w|<=R, phi_R=w^2 and r(w)<=w^2. Thus Delta(w)>=2;
it is nonnegative everywhere and at most 3. RPC12 implies
K_Delta>=1.8 kappa, exactly the condition used in RPC11.
The transformed full row at the frozen velocity is (q+b)ell;
no large mark has been discarded.

This is one common smooth spatial/velocity field, and q is its
actual folded selector. Smooth even perturbations b preserve a
continuous smooth-test generator and can be realized by RRP's
structurally bounded actual-law construction. All these laws have
the SAME initial prior and field.

At this frozen prior the phase and receiving errors are
O_{N,R}(alpha), the full velocity curvature is O_R(alpha^2),
and the full field square is O_R(alpha^4). The constants in the
first estimate are allowed to depend on the already fixed stripe
mesh. No uniform-in-N fixed-horizon native statement is hidden here.

One may even prescribe the initial classical time tangent on an
interior phase box by

\[
 \partial_tW(0,x,v)=-v\,\partial_xW_0(x,v)-L_2W_0(x,v).
 \tag{RPC16}
\]

This makes the original pointwise equation TW+L_2W=0 hold at that
instant, with k*=2 in [1,3], and gives |TW|=O_R(alpha^2) there.
A smooth local extension realizing this jet exists by a cutoff
away from the interior box. It is NOT asserted to obey the
pointwise equation on any structural future interval. The
positive current is therefore not an artifact of omitting the
initial equation, but future compatibility remains essential.

## 4. What randomized perturbations do and do not change

Suppose a parameter Theta is sampled independently of the initial
phase/tag and a row q+b_Theta is selected. At the frozen time,
conditioning on Theta does not change P_i or u. Whether Theta is
retained as an observed record or integrated out, RPC3 is linear
in b. Therefore

\[
 E_\Theta {\cal J}(q+b_\Theta)
       ={\cal J}(q+E_\Theta b_\Theta).
 \tag{RPC17}
\]

In particular a pointwise mean-zero randomized perturbation leaves
the frozen signed current EXACTLY unchanged. An arbitrary mixture
of perturbations still satisfies the strict positive RPC11 lower
bound.

If auxiliary independent random marks are refreshed at each jump
and integrated out with mean-zero b, their projected compensator
is the original q nu. This operation supplies no new generator
term. No uniqueness or equality of selected Hunt laws is inferred
when the martingale problem is not known to be unique.

After positive time, Theta generally correlates with the path and
tag through its changed dynamics. Replacing its conditional row by
the initial mean is then invalid. The legitimate consequence of
RRP is that the full native bounds can be recomputed on each actual
law, and then averaged by Tonelli, because the field is common.
That dynamic uniformity could still be useful. This note proves
only that neither instantaneous optimization nor fresh independent
randomization of the small row freedom automatically converts the
original signed covariance into a coercive current.

## 5. Remaining actual-law obligation

The following steps are still open here:

1. Use the uniform family of RRP native bounds on one structural
   future interval, rather than just its initial tangent.
2. Construct an admissible control or an average of actual laws whose
   product-source descendants have a quantitative common spatial
   overlap, or bound the actual/reference adjoint remainder in ANS.
3. Retain each law's own posterior, source, original exit and
   overshoot throughout that comparison.

RPC does not refute such a dynamic argument, does not provide an
actual positive-age native counterexample, and does not resolve
the authoritative Holder target.

Sources read: RRP 7978aef8a32b6a7c415db34ab3af4cb37647951b;
SFR v2 0f7147e2882bfee47f10c80b645d672b03ada6af, matching root audit
516f3ecb324f7a922df3a7bfefbf16b695adf3ef;
CPB 9c264371414cff9e6206dfe9c9abb6c36147c00d;
TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc;
ANS v2 336f1067855d825b41fab7a7dab3a2e1499d31cd, matching independent
audit f16866818bcabeee801f8f83c230aabf8766cbcc.
Written through the functioning GitHub connector after the local
runtime outage. No local computation or actual future solution
is claimed.
