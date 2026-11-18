# Exact receiving and output surpluses in the native shared currents

Date: 2026-11-18 UTC. Author: /root/native_current.
Identifier: **NPS31**, version 2.
Version 1 is preserved at blob 7b7ff1176b74cbfa8d770b541111afd00744607b.
Version 2 clarifies that horizon KL decomposes, rather than adds to,
the already retained per-horizon surplus; no formula or current changes.
Status: exact nonnegative refinements of NPR31 and EMB31 on their
unchanged actual law. No sign of the remaining coefficient covariance
is established.

This note retains the terms discarded by the shared scalar minimization
and by its output Jensen step. The receiving ratio is the ONE actual
ratio at a fixed physical sender and mark. It cannot be chosen
separately for different outputs or observation horizons. The new
expressions give quantitative variance terms for that restriction.

Exact sources read here are NPR31 v2,
6701e4b48e0e6bda299adf99c30bd9d35faebad4, and EMB31 v1,
fccaa59496b2f27bb6c799f25835a34772820041. Their actual common CPB row,
complete receiver fields, TKH observation, classical passage, and true
box chronology are retained. This is an algebraic strengthening of
those complete ledgers, not a replacement-law argument.

## 1. The power reservoir: an exact scalar remainder

Fix an actual sender, tag, and full physical mark. Write h for its
positive sender weight, s=h'/h for its actual receiving ratio, and
B,B'>0 for the backprojected Brier first variation at sender and
receiver. Put

\[
 a={m\over m+1},\qquad b={1\over m+1},\qquad
 J=B^a(B')^b,\qquad s_*=(B/B')^a .
\]

The symbols a,b in this section are exponents, not jump rates. With
NPR's functions

\[
 \Phi_m(s)=s-1+m(s^{-1/m}-1),\qquad
 D_m(B,B')=B'+mB-(m+1)J,
\]

there is the exact identity

\[
 B\Phi_m(s)+(s-1)(B'-B)
       =-D_m(B,B')+J\Phi_m(s/s_*).                 \tag{NPS1}
\]

Indeed the left side is
\(B'(s-1)+mB(s^{-1/m}-1)\), and
\(B's_*=B s_*^{-1/m}=J\). The final term in NPS1 is
nonnegative and vanishes precisely at the scalar minimizing ratio.
It retains the actual s; it does not substitute that minimizer into
the physical law.

## 2. The power output gap is a relative affinity

Let \(g(y)=G_r(y-\Xi_rz)\), a probability density at the same actual
sender, and write \(\beta=\beta_i(y)\),
\(\beta'=\beta_i(y+D_rw)\). Then
\(B=\int g\beta\), \(B'=\int g\beta'\). Define the two probability
densities, with respect to dy,

\[
 \pi(y)={g(y)\beta(y)\over B},\qquad
 \pi'(y)={g(y)\beta'(y)\over B'} .
\]

They are positive in the two-population regime of NPR; formulas with
zero mass follow by the usual nonnegative limit. Direct calculation
gives the exact Jensen gap

\[
\begin{split}
 {\cal J}_m
 &:=\int gD_m(\beta,\beta')-D_m(B,B')\\
 &=(m+1)J\left[1-\int\pi^a(\pi')^b\right]\ge0.
\end{split}                                                       \tag{NPS2}
\]

The inequality follows from Holder, or weighted arithmetic-geometric
mean. Thus NPS2 is a gap between two output probability measures at the
same sender; it is not a comparison between independently fitted
priors.

Together the exact receiving and output gaps are

\[
\begin{split}
 {\cal R}_m
 &:=J\Phi_m(s/s_*)+{\cal J}_m\\
 &=\int g\,\beta^a(\beta')^b
       \Phi_m\left({s\over(\beta/\beta')^a}\right)dy .
\end{split}                                                       \tag{NPS3}
\]

The second line makes explicit that the single actual s is tested
against all output preferences at once.

For \(0<m<1\), the following elementary lower bounds are available:

\[
 \Phi_m(t)\ge(\sqrt t-1)^2,\qquad
 \Phi_m(t)\ge m(t^{-1/(2m)}-1)^2 .                  \tag{NPS4}
\]

For example, the first is equivalent to
\(m x^{-2/m}+2x\ge m+2\), \(x=\sqrt t\), which is weighted
arithmetic-geometric mean. The second follows in the same way from
\(t+2m t^{-1/(2m)}\ge1+2m\).

Since \(a\le b\), weighted Young's gap also gives

\[
 1-\int\pi^a(\pi')^b
       \ge a\int(\sqrt\pi-\sqrt{\pi'})^2 .
\]

One proof sets \(x/y=t^2\) in the pointwise gap and uses concavity
\(t^{2a}\le1-2a+2at\). Consequently

\[
 {\cal J}_m\ge
        mJ\int(\sqrt\pi-\sqrt{\pi'})^2.              \tag{NPS5}
\]

These are full-mark bounds; no small-mark expansion is needed.

## 3. The resulting refinement of the power current

Let \({\cal P}_m\) be the sum/integral of
\(q(t,z,w)h(z){\cal R}_{m,i}(t,z,w)\) over the original tags, senders,
and complete mark measure. It is nonnegative. The exact steps of NPR
therefore give, on the same true-box-live law,

\[
 dE\ge
 [\,{\cal X}_q+\tfrac12{\cal D}_{q,m}
          +{\cal S}_{\rm native}+{\cal P}_m\,]dt
       -d{\cal R}_{\rm box}^h .                    \tag{NPS6}
\]

NPR's already retained deformed square pays the actual TKH copy exactly
as before. Neither that square nor the native curvature is spent again
in NPS6. The new term is exactly what was dropped by NPR's scalar
minimum and Jensen bounds.

If s=1, the total source/cross expression in NPS1 is zero.
In that case NPS3 is exactly the output debit
\(\int gD_m(\beta,\beta')\), so adding the surplus restores the full
original physical square. This is a useful check against accidentally
creating a new positive source when the feature is constant.

## 4. The mass-padded exponential: exact KL remainders

Now use EMB31's \(h=e^{-kF}\), \(A=16\), \(\tau=1/2\), and

\[
 b_i=A+\beta_i,\quad B_i=\int g b_i,\quad
 a_y=\tau b_i(y),\quad
 c_y=\tau b_i(y)+b_i(y+D_rw)-b_i(y).
\]

All \(a_y,c_y\) are positive; in particular \(c_y\ge7\).
For one sender put

\[
 \bar a=\int g a_y=\tau B,\qquad
 \bar c=\int g c_y=\tau B+B'-B,\qquad
 s_*={\bar a\over\bar c}.
\]

Write \(\Phi_\infty(s)=s-1-\log s\) and
\({\rm KL}(a\Vert c)=a\log(a/c)-a+c\). The exact scalar formula is

\[
 \tau B\Phi_\infty(s)+(s-1)(B'-B)
   =-{\rm KL}(\bar a\Vert\bar c)
          +\bar a\Phi_\infty(s/s_*).                \tag{NPS7}
\]

The scalar gap is again nonnegative and uses the actual receiver.
Let

\[
 \pi_a(y)={g(y)a_y\over\bar a},\qquad
 \pi_c(y)={g(y)c_y\over\bar c}.
\]

The log-sum identity gives the exact output Jensen gap

\[
 \int g\,{\rm KL}(a_y\Vert c_y)
          -{\rm KL}(\bar a\Vert\bar c)
        =\bar a\,{\rm KL}(\pi_a\Vert\pi_c)\ge0.       \tag{NPS8}
\]

Thus the complete unspent exponential surplus is

\[
\begin{split}
 {\cal R}_\infty
 &=\bar a\,[\,\Phi_\infty(s/s_*)
                     +{\rm KL}(\pi_a\Vert\pi_c)\,]\\
 &=\int g(y)a_y
             \Phi_\infty\!\left({s c_y\over a_y}\right)dy\ge0 .
\end{split}                                                       \tag{NPS9}
\]

No part of the retained \((1-\tau)\) exponential source in EMB12 was
used to obtain NPS9. This surplus belongs entirely to the part
\(\tau B\Phi_\infty+(s-1)\delta B\) already spent by EMB7--9.

The bound \(\Phi_\infty(t)\ge(\sqrt t-1)^2\) follows from
\(x-1-\log x\ge0\), applied to \(x=\sqrt t\). Also let
\(\ell_y=c_y/a_y\). Here

\[
 {7\over8}\le\ell_y\le{9\over8},\qquad
 {\rm KL}(\pi_a\Vert\pi_c)
       =\log\mathbb E_{\pi_a}\ell-\mathbb E_{\pi_a}\log\ell .
\]

The uniform convexity of minus log on this interval yields

\[
 {\rm KL}(\pi_a\Vert\pi_c)
       \ge {1\over2(9/8)^2}
                          \operatorname{Var}_{\pi_a}(\ell).
                                                               \tag{NPS10}
\]

In particular the gap controls a true sender-conditioned output
variance of the receiving Brier increment, with its exact denominator
\(\ell=1+\delta\beta_i/[\tau(A+\beta_i)]\).

## 5. The refined mass-padded complete current

Let \({\cal P}_\infty\) be the sum/integral of
\(q h{\cal R}_{\infty,i}\) over the original physical population,
tags and all marks. Then EMB12 strengthens to

\[
 dE_A\ge
 [\,{\cal X}_q+\tfrac12{\cal D}_q
   +{\cal S}_N+\tfrac12{\cal S}_\Phi
   +{\cal P}_\infty\,]dt-d{\cal R}_{\rm box}^A .       \tag{NPS11}
\]

EMB's remaining \(5/56\) fraction of the physical square could also
be kept. Its existing coarse gap, polynomial fine Brier bound, and
true receiving removal estimate are unchanged. The positive mass
offset is still present at both faces and is still paid as in EMB14--15.

All identities can first be read at fixed classical stage, positive
observation floor and finite symmetric mark annulus. Their nonnegative
remainders pass by Fatou. They are the same finite quantities obtained
by the exact source/product algebra before the inequalities in the
parent ledgers; no favorable infinity is subtracted from a signed
uncontrolled term.

## 6. One physical receiver can also be shared across horizons

At a fixed physical sender (t,z,i,w), h and s do not depend on the
observation horizon T. Therefore one may apply NPS7--9 after aggregating
the output variable over ANY finite positive horizon measure, with the
posterior decision for each horizon frozen at its actual population.
Normalize that measure to mass one and use the joint probability
kernel \(d\omega(T)G_{T-t}(y-\Xi_{T-t}z)dy\).

NPS8 is then the KL divergence between two probability measures on
the full pair (T,y). Its chain rule gives

\[
 {\rm KL}(\pi_a^{T,y}\Vert\pi_c^{T,y})
 ={\rm KL}(\pi_a^T\Vert\pi_c^T)
   +\int\pi_a^T(dT)
            {\rm KL}(\pi_a^{y\mid T}\Vert\pi_c^{y\mid T}). \tag{NPS12}
\]

The first term is a nonnegative horizon gap within the same total
surplus. More explicitly, if a_T,c_T are the output-integrated positive
slots at horizon T, then

\[
 \int a_T\Phi_\infty(s c_T/a_T)d\omega(T)
 =\bar a\Phi_\infty(s\bar c/\bar a)
       +\bar a\,{\rm KL}(\pi_a^T\Vert\pi_c^T).
\]

Thus the joint (T,y) surplus equals the horizon integral of the already
retained per-horizon surplus in NPS9. The horizon KL decomposes part of
that same quantity; it is not added a second time on top of the integral
of P_infinity in NPS11. Applying the scalar minimum separately and then
discarding each remainder loses this structure. The same shared-receiver
aggregation is valid for the power identity.

This is an algebraic statement at fixed t. It does not differentiate
a changing horizon mask or discard a physical time face. The positive
horizon integral of the complete parent current is taken with precisely
the original time domain and faces.

## 7. What this does and does not decide

NPS6 and NPS11 strengthen the sufficient signed gates by keeping
actual nonnegative terms that their parent reductions discard. They
make the shared-output and shared-horizon restriction quantitative.
They do not by themselves control the signed coefficient-bit covariance.
A constant feature restores the old physical current, which can have
an adverse covariance contribution for a general common-row prior;
one cannot infer a universal sign merely from the positivity of
NPS5 or NPS10.

The new executable task is to compare the remaining native spatial
covariance with the retained physical square, the actual curvature,
and the exact relative probability gaps above, using the same native
history. NVD31 still supplies the paid velocity replacement. No actual
spatial commutator or inverse compression bound is proved in this note.

