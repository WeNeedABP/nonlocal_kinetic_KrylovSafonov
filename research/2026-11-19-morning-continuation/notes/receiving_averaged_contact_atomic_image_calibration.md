# Compatible center averaging can retain atomic original contact images

Date: 2026-11-19 UTC. Author: /root/receiving.
Identifier: **CMA32**, version 1.
Status: auxiliary calibration for 0<sigma<1; independent audit requested.
This is not a native alpha-to-zero counterexample or a target refutation.

SCM32 supplies a new actual law paying averaged original contacts.
This note tests the specific additional implication
"full phase center density plus a smooth full-dimensional averaging
parameter makes the original contact image absolutely continuous."
That implication is false even with two complementary bounded fields,
zero unaveraged birth, uniform two-sided original source, and uniform
full receiving curvature. The exact native divergent-height pair
is deliberately distinguished in Section 6.

## 1. Original smooth complementary fields and their full source

Work in d=1 and fix 0<sigma<1. Choose 0<a<1/8. Let g be the 2a-periodic
triangular wave
\[
                  g(r)=a^{-1}\operatorname{dist}(r,2a\mathbb Z).
\]
Thus 0<=g<=1, g(0)=0, g(a)=1, and g(r+a)=1-g(r). It is globally
a^{-1}-Lipschitz. Let g_n be its convolution on the circle with an
even, nonnegative smooth approximate identity of support shrinking
to zero. Put m_n=g_n(0); then m_n tends to zero, g_n(a)=1-m_n,
and these are its minimum and maximum. Define
\[
 f_n(x,v)=\tfrac12[g_n(x)+g_n(v)],\quad
 h_{0,n}=f_n-m_n,\quad h_{1,n}=1-m_n-f_n.              \tag{CMA1}
\]
The fields are globally smooth, nonnegative and bounded. They satisfy
\[
 h_{0,n}+h_{1,n}=1-2m_n,\qquad
 h_{0,n}(0,0)=0,\quad h_{1,n}(a,a)=0.                 \tag{CMA2}
\]
They are time independent. Use the SAME original constant even stable
row, for example k=1 and lambda=Lambda=1.

Their uniform Lipschitz and boundedness bounds give, for every x,v,w,
\[
 |\delta_w^2h_{i,n}(x,v)|\le C_a\min(|w|,1).
\]
Consequently
\[
 \sup_{x,v,n}\int|\delta_w^2h_{i,n}(x,v)|\,|w|^{-1-\sigma}dw
                  \le C_{a,\sigma}<\infty.           \tag{CMA3}
\]
This includes both small and arbitrarily large marks; sigma<1 is
exactly what permits the Lipschitz small-mark majorant.

On the original source region |x|<1, |v|<1, both source signs obey
\[
 |(\partial_t+v\partial_x+L_k)h_{i,n}|
                    \le C_{a,\sigma}.                \tag{CMA4}
\]
Indeed |v partial_x h_i|<=C_a there and CMA3 bounds L_k h_i.
Thus this example does not use an unbounded negative off-contact
source of the kind appearing in SCJ. It also does not discard the
original exterior velocity values.

## 2. A whole open set of full-phase centers has one limiting contact

Fix delta,b>0 and a finite T_0>0. Use the same compatible quadratic
penalty as SCM:
\[
 Q_t(x,c;y,v)=\frac{|x-y-t(c-v)|^2}{2\delta}+b|c-v|^2,
                         \quad 0\le t\le T_0.         \tag{CMA5}
\]
Write z_0=(0,0), z_1=(a,a), and h_0=f, h_1=1-f for the uniform
limits of CMA1, where f=[g(x)+g(v)]/2.

There are fixed open phase balls E_i around z_i such that, for
every t in [0,T_0] and every center z in E_i, the UNIQUE global
minimizer of h_i(z')+Q_t(z;z') is z_i.

Here is a direct global proof. Near z_i,
\[
                    h_i(y,v)=\frac{|y-x_i|+|v-v_i|}{2a}.
\]
The quadratic forms Q_t have uniformly positive and finite smallest
and largest eigenvalues on the fixed time interval. For a center
sufficiently close to z_i, expansion of the quadratic gives, inside
a fixed small neighborhood of z_i,
\[
 h_i(z')+Q_t(z;z')-Q_t(z;z_i)
       \ge c_a|z'-z_i|+c_Q|z'-z_i|^2>0
\]
unless z'=z_i. The linear cross term is absorbed by the cone slope,
uniformly in t. Outside that neighborhood, nonnegativity of h_i
and the positive quadratic distance give a fixed positive lower
bound, whereas Q_t(z;z_i) tends uniformly to zero as z approaches
z_i. Decrease E_i so that no remote periodic minimum can compete.
This proves the GLOBAL statement, including all remote velocities.

The objectives h_{i,n}+Q_t converge uniformly to h_i+Q_t. Their
global minimizers stay in a common compact by the penalty. The
preceding strict, uniform gap therefore gives
\[
 \sup_{\substack{0\le t\le T_0\\z\in\overline E_i'}}
 \sup_{z'\in\operatorname{argmin}(h_{i,n}+Q_t)}
                             |z'-z_i|\longrightarrow0           \tag{CMA6}
\]
for every fixed smaller compact center ball E_i' inside E_i.
This conclusion covers every actual minimizer policy, not merely a
convenient selected branch. In particular all such source contacts
lie in the original |x|,|v|<1 source box for large n.

## 3. Compatible full-dimensional smoothing does not alter that image

Let tau_e be SCM's compatible center translation,
\[
       \tau_e(t,x,c)=(t,x+e_x+t e_v,c+e_v).
\]
Choose a smooth nonnegative probability density rho_eta with genuine
two-dimensional support, contained in |e|_Q<=eta. Fix eta>0 so small
that
\[
        z\in E_i'',\quad e\in\operatorname{supp}\rho_\eta,\quad
        0\le t\le T_0
                    \ \Longrightarrow\ \tau_e z\in E_i',        \tag{CMA7}
\]
for a further smaller center ball E_i''.

Set U_{i,n}=inf(h_{i,n}+Q_t) and
V_{i,n}=int U_{i,n}(tau_e z)rho_eta(e)de. For each translated
center choose any actual global original contact
(Y_{i,n},V^c_{i,n})(t,tau_e z). By CMA6--7,
\[
 \sup_{t,z\in E_i'',e\in\operatorname{supp}\rho_\eta}
   (|Y_{i,n}-x_i|+|V^c_{i,n}-v_i|)\longrightarrow0.     \tag{CMA8}
\]
The e average is over a genuine smooth full-dimensional parameter,
but its entire original contact image still converges to one point.
No translation is subtracted from that original contact: SCM's
source really evaluates h_i at the contact of the translated center.

## 4. The center laws can themselves have full phase densities

To keep the law statement concrete, use SCM14's smooth selector for
V_{i,n}, with a fixed
\[
                  \sigma<\kappa<2-\sigma/2
\]
and epsilon>0. This interval is available for every sigma<1.
The row lies in one fixed positive stable interval.

Since 0<=U_{i,n}<=h_{i,n}<=1 and rho_eta is fixed, V_{i,n} and all
its phase derivatives are bounded uniformly in n on the fixed time
strip. In particular
\[
 |\delta_w^2V_{i,n}|\le C_{\eta,Q}\min(|w|^2,1),\qquad
 |q_{i,n}-m|\le C_{\eta,Q,\epsilon}\min(|w|^{2-\kappa},1).
\]
Thus the full unweighted rate-square action to the constant midpoint
is uniformly finite:
\[
 \sup_{t,z,n}\int|q_{i,n}(t,z,w)-m|^2|w|^{-1-\sigma}dw
                                                  \le C<\infty. \tag{CMA9}
\]
The strict inequality 4-2kappa>sigma is exactly the small-mark
integrability needed here. The outer tail is finite.

The bounded-action marked likelihood and its reverse construct a
conservative law equivalent on every fixed finite time interval
to the additive midpoint kinetic stable law. Evenness leaves the
symmetric compensated drift unchanged. The additive kinetic stable
law has an absolutely continuous full-phase marginal at every
positive time: its characteristic function is the exponential of
-minus a positive multiple of int_0^t|eta+(t-s)xi|^sigma ds,
which is integrable in (xi,eta). Hence these actual center laws
also have full-phase densities.

This density claim is specific to CMA9 and does not invoke such a
claim for arbitrary stable-comparable rows. The relative-entropy
bound from CMA9 is uniform in n. In particular any retained path-law
limit is still absolutely continuous relative to the corresponding
fixed additive law, by lower semicontinuity of relative entropy.

SCM's source formula applies to these SAME laws up to the honest
source-contact-valid stop. It pays the averaged original curvature
in CMA3. Its averaged birth is at most eta^2, while the original
unaveraged birth is exactly zero. No old source occupation has been
transferred to the new row.

## 5. Positive actual occupation produces an atom at the original position

Start the ith center law at z_i. Choose once a sufficiently small
0<T<=T_0. Its upper-row velocity maximal estimate and X'=C imply
\[
            \Pr\{Z_t\in E_i''\text{ for all }0\le t\le T\}
                                                    \ge1/2,     \tag{CMA10}
\]
uniformly in n. To verify this, first require the velocity increment
supremum to be smaller than a fixed fraction of the E_i'' radius;
its failure probability is at most C T times that radius^(-sigma).
Then decrease T so the deterministic initial-velocity flight and
the integrated allowed velocity increment stay in the spatial
radius. The chosen original source contacts are valid on this event.

Define the actual, averaged ORIGINAL contact occupation restricted
to centers in E_i'' by
\[
 \nu_{i,n}(dt,dy,dv)=dt\,E\left[
  {\bf1}_{\{Z_t\in E_i''\}}
  \int\rho_\eta(e)\,
       \delta_{(Y_{i,n},V^c_{i,n})(t,\tau_eZ_t)}(dy,dv)\,de
                              \right].
\]
It is a submeasure of the same averaged contact occupation paid by
SCM. On t in [T/2,T], its time density is at least 1/2 by CMA10.
By CMA8, every retained weak limit has the form
\[
                 \nu_i(dt,dy,dv)=p_i(t)\,dt\,\delta_{z_i}(dy,dv),
                 \qquad p_i(t)\ge1/2                 \tag{CMA11}
\]
on that interval, after subsequence extraction of the bounded time
densities. The two original spatial marginals are supported at
x_0=0 and x_1=a, respectively, and are mutually singular there.

Thus smooth full-dimensional center averaging, actual full-phase
center density, fixed finite heights, full receiving curvature and
bounded paired original source do not by themselves force common
original contact-image measure. The collapse occurs on a positive
physical-time interval under actual source laws, not only at one
unpriced deterministic time or on a formal graph.

## 6. Exact scope relative to the native target

CMA1--2 have bounded complementary height tending to ONE. They do
not have the native identity h_0+h_1=alpha^{-1}+controlled barriers
with a structural source bound as alpha tends to zero and unit
sharp anchors. Multiplying these fields by alpha^{-1} multiplies
their original source bound and full curvature by the same factor.
That operation does not meet the native O(1) normalized source.

The profiles f_n are uniformly Lipschitz and satisfy the target
equation with uniformly bounded source on its source region.
They therefore do not refute any target Holder estimate.

This calibration only rules out a geometry-only contact-image
argument based on the ingredients explicitly listed above. A new
proof using the actual native divergent complementary height,
unit normalization, source-sign cancellations, or the exact
history-dependent receiving ledger is not excluded.

Provenance: SCM32
alternative_semiconcave_uniform_mollification_source.md,
b4c68977385d1d6a635f03053c869feba41cf9d7,
was read completely. The prior PSC, SAO, SDO and SCJ sources were
also read in full before this test. In particular SCJ's one-sided
source failure and SAO's actual shear covariance were not
reinterpreted as native contact-image counterexamples.
