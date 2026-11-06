# Source-weighted velocity coarsening at near-extremal contacts

Date: 2026-10-27. Author: /root/viscosity_approximation.
Status: exact auxiliary identities and a scoped analytic obstruction,
author checked. No bounded-rate replacement theorem for the full failure
profiles is proved.

Inputs: the exact TVA realizing kernel, NPC's controlled-contact purity,
WCR/CSO's bounded classical failure functions, and SAC's first-jump
identity. The point of this note is to isolate the weaker SIGNED
occupation errors actually needed for a fixed velocity coarsening.

## SCW1. An exact coarsening identity

Let \(F\) be a bounded classical function, \(0\leq F\leq1\), on the
required receiving strip, with

\[
              TF=L_KF+h,\qquad |h|\leq H.
\]

Suppose, as for a TVA kernel before or after the SAC channel split,

\[
 K(z,j)=\mu_0(j)+D(z,j),\qquad D\geq0,\quad D(z,j)=D(z,-j),
\]

where \(\mu_0\) is the fixed additive baseline and

\[
                  D(z,j)\leq C_0|j|^{-d-\sigma}.
\]

Before the split, \(\mu_0=a_0|j|^{-d-\sigma}\); after it,
\(\mu_0=a_0|j|^{-d-\sigma}-J(j)\). The fixed \(J\) is supported away
from zero and the baseline remains positive. Each original TVA
remainder is supported above an individual positive cutoff.

Fix a macroscopic \(r>0\), below the inner support radius of \(J\)
if it has already been split. Define

\[
 K^{[r]}(z,j)=\mu_0(j)+{\bf1}_{|j|\geq r}D(z,j).                \tag{SCW1.1}
\]

The stable ellipticity and increment evenness are preserved.
The adaptive rate now obeys the UNIFORM bound

\[
          N_r\leq C_{d,\sigma}C_0 r^{-\sigma},                 \tag{SCW1.2}
\]

regardless of the original TVA cutoff. For

\[
 \delta_jF(z)=F(t,x,v+j)+F(t,x,v-j)-2F(t,x,v),
\]

the same function solves the exact equation

\[
          TF=L_{K^{[r]}}F+h+R_r,\qquad
          R_r(z)={1\over2}\int_{|j|<r}\delta_jF(z)D(z,j)\,dj.  \tag{SCW1.3}
\]

No continuity of \(D\) is used. In particular

\[
 |R_r(z)|\leq {C_0\over2}E_r(z),\qquad
 E_r(z)=\int_{|j|<r}|\delta_jF(z)|\,|j|^{-d-\sigma}\,dj.        \tag{SCW1.4}
\]

The ordinary Hessian estimate \(E_r\leq C\|D_v^2F\|r^{2-\sigma}\)
is one sufficient bound, but (SCW1.3) is the actual source and can be
much smaller or have a favorable sign.

## SCW2. Only two one-sided occupation budgets are needed

Coarsen the original full kernel first, and then split the same fixed
testing channel \(J\), whose support is disjoint from \(|j|<r\).
Let the two actual coarsened residual processes start at the common
physical time and the common initial velocity law in CSO, and stop in
its fixed domain. Their adaptive proposal rate is bounded by (SCW1.2).

SAC's low-start identity, applied to \(F\), uses the source only through
its NEGATIVE part: backward Dynkin has drift \(-h-R_r\).
For the high start, apply the same identity to \(1-F\); it uses only
the POSITIVE part of \(h+R_r\).
Consequently the exact receiving function \(m\in[0,1]\) satisfies

\[
 \int m\,d\nu_{[r]}^-
 \leq {\,\mathbb E F(Z_0^-)+HT+
             \mathbb E_{[r],-}\int_0^{T\wedge\eta}(R_r)^-(Z_s)\,ds
       \over j_0|A_1|},                                      \tag{SCW2.1}
\]
\[
 \int(1-m)\,d\nu_{[r]}^+
 \leq {\,\mathbb E(1-F(Z_0^+))+HT+
             \mathbb E_{[r],+}\int_0^{T\wedge\eta}(R_r)^+(Z_s)\,ds
       \over j_0|A_1|}.                                      \tag{SCW2.2}
\]

Dropping the discount in the nonnegative source-error terms only enlarges
the right sides. All laws in these two expressions are the ACTUAL
coarsened residual laws. No expectation under the uncoarsened process
may be substituted without a separate comparison.

For CSO's functions, \(H=O(\alpha)\) and the two initial deficits are
\(O(\alpha)\). Thus it would suffice, for ONE fixed \(r>0\), to prove

\[
 \mathbb E_{[r],-}\int_0^{T\wedge\eta}(R_r)^-(Z_s)\,ds+
 \mathbb E_{[r],+}\int_0^{T\wedge\eta}(R_r)^+(Z_s)\,ds=o(1)
                                                       \quad(\alpha\downarrow0).
                                                               \tag{SCW2.3}
\]

The stronger bound \(O(\alpha)\) is not necessary. A fixed-cutoff
positive overlap such as BCR, on a suitably chosen fixed annulus/domain
and horizon, would then contradict the common-part upper bound obtained
from (SCW2.1)--(SCW2.2).

This is a source-weighted coarsening criterion, weaker than constructing
a uniform pointwise source \(O(\alpha)\) everywhere. Neither (SCW2.3)
nor its stronger absolute-energy version is established here.

## SCW3. Actual controlled contacts do permit a fixed coarse cutoff

At an NPC contact with structural jets, source \(H=O(\alpha)\), and
near-unit endpoint gap, the compensated absolute receiving integrals
give

\[
              \int|\delta_jF(z_i)|\,|j|^{-d-\sigma}\,dj
                                                   \leq C\alpha
              \quad(i=0,1).                                 \tag{SCW3.1}
\]

The affine compensations cancel in the centered second difference.
Thus at these actual BASE phase points, every fixed coarsening has
\(|R_r(z_i)|\leq C\alpha\), with no restriction on how small the original
TVA cutoff was.

In fact the unfavorable sign can be bounded just from the local
supporting jets: at the low endpoint, the contact gives
\(\delta_jF(z_0)\geq-C\alpha|j|^2\) for fixed small \(j\); at the high
endpoint it gives the reverse upper bound. Hence

\[
                  (R_r)^-(z_0)+(R_r)^+(z_1)
                        \leq C\alpha r^{2-\sigma}             \tag{SCW3.2}
\]

for \(r\) within the fixed test radius. These are precisely the signs
in (SCW2.1)--(SCW2.2).

A bounded classical near-extremal function can also be placed at an
actual weighted pair maximum directly. If \(0\leq F\leq1\),
\(H=O(\alpha)\), and one compact same-time pair has gap \(1-O(\alpha)\),
take a fixed comparison product region strictly inside the equation
region, containing that pair with a fixed margin. Choose a smooth
nonnegative \(\Psi\) on the pair region, bounded at the known pair,
which diverges at its lower-time, spatial, and base-velocity boundaries;
reciprocals of the squared-ball boundary distances and \((t-a)^{-1}\)
are examples. Maximize \(A/(1+\alpha\Psi)\). Its maximum is
\(1-O(\alpha)\), and boundedness forces every maximizing point into
\(\Psi\leq C\). Thus the winner stays a structural distance inside
the equation region, where all required test jets are bounded.
The upper time cap uses the usual past-time convention.
The fixed jets and the elementary far-receiver bounds
\(F_{\rm high}(a)-F_{\rm high}(v)\leq C\alpha\) and
\(F_{\rm low}(a)-F_{\rm low}(v)\geq-C\alpha\) give the same endpoint
energy argument. A sharp global modulus is not needed for this
particular contact-energy conclusion.

The conclusion concerns the two contact base velocities. It does NOT
bound the energy when the base velocity is moved around the whole
receiving fibre, and it gives no positive time/spatial thickness for
the region on which the source error is small.

## SCW4. Fibre purity does not control averaged small-jump energy

Here is an explicit obstruction to an inference based only on the
already available purity and sharp velocity modulus. It is an analytic
test family, not a solution of the kinetic equation.

Work first in one velocity dimension. Choose a fixed interval \(I\)
away from zero, and a smooth nonnegative cutoff \(\chi\), supported away
from zero and equal to one on a neighborhood of \(\overline I\).
For \(0<\alpha\ll1\), choose

\[
       \epsilon_\alpha=\alpha^{1/(2\alpha)},\qquad
       g_\alpha(v)={\alpha\over2}\chi(v)
                              [1+\sin(v/\epsilon_\alpha)].    \tag{SCW4.1}
\]

Then \(0\leq g_\alpha\leq C\alpha\), \(g_\alpha(0)=0\), and

\[
        \int|g_\alpha(w)-g_\alpha(0)|
                          |w|^{-1-\sigma}\,dw\leq C\alpha.    \tag{SCW4.2}
\]

The same bound holds for the complete centered-difference energy at
the contact velocity zero, because the cutoff support stays a fixed
distance away.

The usual elementary interpolation between the supremum and Lipschitz
bounds gives

\[
 [g_\alpha]_{C^\alpha(\mathbb R)}
       \leq C\alpha\epsilon_\alpha^{-\alpha}
       =C\sqrt\alpha\leq1                                    \tag{SCW4.3}
\]

for sufficiently small \(\alpha\). Explicitly, use
\(|g(v)-g(w)|\leq\min(C\alpha,C\alpha|v-w|/\epsilon_\alpha)\)
and divide by \(|v-w|^\alpha\). Thus a sharp constant-one velocity
modulus does not remove the example.

For base velocities in \(I\) away from its boundary and increments
\(|j|\asymp\epsilon_\alpha\), the cutoff is identically one and

\[
 \delta_jg_\alpha(v)
        =\alpha\sin(v/\epsilon_\alpha)
                         [\cos(j/\epsilon_\alpha)-1].
\]

For every fixed \(r>0\), therefore,

\[
 \int_I\int_{|j|<r}|\delta_jg_\alpha(v)|
                          |j|^{-1-\sigma}\,dj\,dv
                  \geq c\alpha\epsilon_\alpha^{-\sigma}
                  \longrightarrow\infty.                    \tag{SCW4.4}
\]

Choose increments in a fixed scaled interval on which
\(1-\cos(j/\epsilon_\alpha)\) is bounded below, and average
\(|\sin(v/\epsilon_\alpha)|\) over the fixed interval.
The same construction in dimension \(d\) uses a cutoff equal to one
on a fixed box and oscillation in its first velocity coordinate;
restrict increments to a fixed scaled box to get the same
\(\epsilon_\alpha^{-\sigma}\) factor.

Thus contact purity, contact energy, a global range \(O(\alpha)\)
on that fibre, and a constant-one \(C^\alpha\) velocity modulus do
not bound the averaged energy needed in (SCW2.3). The family generally
has a large equation residual, so it does not refute a theorem that
uses the full kinetic PDE. It precisely identifies the extra PDE
input required by a source-weighted cutoff attempt.

## SCW5. What remains specific to TVA

The TVA realizing adaptive multiplier is

\[
 (\Lambda-\lambda){\bf1}_{|j|>\epsilon}
 [\,\theta(z,F)\beta(\delta_jF/\eta)
             +(1-\theta(z,F))\beta(-\delta_jF/\eta)\,].
\]

It contains a smooth sign selection, but its properness parameter
\(\theta\) is determined by the local ordered barriers \(a,b\);
it is not controlled by the global level \(F\) alone.
In particular, \(F=O(\alpha)\) does not imply \(\theta=1-O(\alpha)\),
and \(1-F=O(\alpha)\) does not imply \(\theta=O(\alpha)\).
Using such a level relation to pay the unfavorable signs in SCW2
would be an additional unproved assertion.

A soft threshold can bound the adaptive rate by
\(C\alpha^{-1}\int|\delta_jF|\nu(dj)\), so it is useful at a controlled
contact. SCW4 explains why this observation supplies no uniform rate
on an entire initial velocity average. The next concrete obligation is
the two signed ACTUAL-coarsened-law budgets (SCW2.3), or a genuinely
stronger property of the TVA barriers that implies them.

