# A fixed almost-[0,1] range on a backward strip from the weighted pair maximum

Date: 2026-10-27. Derivation: /root and /root/viscosity_approximation.
Status: written auxiliary proof; author checked; separate review requested.
This extends WCE's same-time use after the STF reduction. No full target
resolution or physical-winner overlap is claimed.

Inputs: weighted_characteristic_pair_envelope_20261027a.md (WCE),
same_time_sharp_failure_profiles_20261027a.md (STF), and the audited
TVA/TRC approximation. The new observation was proposed by the parent:
separate the two phase extrema in WCE and use their one-sided scalar
time inequalities together with the global bound on their difference.

## WCR1. Same-time setting and separated extrema

Use WCE with \(\tau=0\), applied to an STF profile. Thus the full
time-slice seminorm is at most one, the contact at time zero has gap
one, and \(M=M_\alpha\in[1,1+C\alpha]\). Write

\[
 \psi_+(t,x,v)=\phi_q(x-tv-x_*)+\phi_q(v-v_*),\qquad
 \psi_-(t,x,v)=\phi_q(x-tv)+\phi_q(v),
\]
\[
 \Psi=t^2+\psi_+(t,x,v)+\psi_-(t,y,w).
\]

Define the individual phase extrema

\[
 h(t)=\sup_{x,v}\{u(t,x,v)/M-\alpha\psi_+(t,x,v)\},
\]
\[
 \ell(t)=\inf_{y,w}\{u(t,y,w)/M+\alpha\psi_-(t,y,w)\}.
                                                               \tag{WCR1.1}
\]

They are finite, attained, and continuous on compact time intervals.
Indeed, the same-time growth of \(u(t,\cdot)-u(t,0,0)\) has order
\(\alpha<q\), while the characteristic penalties are coercive for every
bounded time strip. The scalar \(u(t,0,0)\) is continuous and locally
bounded by STF. Thus maximizing points cannot escape to infinity on
such a strip. No maximum principle at infinity is assumed.

Separability gives exactly

\[
 D(t):=h(t)-\ell(t)\leq1+\alpha t^2.                            \tag{WCR1.2}
\]

At the global weighted maximizing time \(\widehat t\) from WCE,

\[
 D(\widehat t)=1+\alpha\widehat t^2.                            \tag{WCR1.3}
\]

Moreover the high and low phase points of that weighted maximizing
pair realize \(h(\widehat t)\) and \(\ell(\widehat t)\), respectively.
The time and all its phase coordinates lie in WCE's structural compact.

## WCR2. Direct viscosity scalar ODEs

On every fixed \([-T_0,0]\),

\[
                 h'\leq C_{T_0}\alpha,\qquad
                 \ell'\geq-C_{T_0}\alpha                     \tag{WCR2.1}
\]

in the one-dimensional viscosity sense.

To prove the upper inequality, let a smooth scalar function \(\zeta\)
touch \(h\) from above at time \(t_0\), and choose an attained winning
phase point there. The function
\(\zeta(t)+\alpha\psi_+(t,x,v)\) is a local-time, global-phase upper
test for \(u/M\). Its kinetic derivative at the contact is simply
\(\zeta'(t_0)\), because \(T\psi_+=0\).
The test has stable-integrable growth \(q<\sigma\).
The actual receiving values lie below it at the touching time.
Hence the upper viscosity inequality and monotonicity of the
extremal yield

\[
       \zeta'(t_0)\leq
               \alpha\mathcal M^+_\sigma\psi_+(t_0,x_0,v_0)
               \leq C_{T_0}\alpha .
\]

WCE4 bounds this generator uniformly in the winning coordinates.
For the lower envelope use
\(\zeta(t)-\alpha\psi_-(t,x,v)\) as a lower test and the lower
viscosity inequality. This gives the second inequality in (WCR2.1).
Past-terminal contacts are handled by the same one-sided convention,
or by approaching the cap from negative times.

These scalar viscosity bounds imply their integrated versions by
one-dimensional comparison. No approximation, density, or adjoint
symmetry is needed in this step.

## WCR3. Both extrema remain within O(alpha) of fixed reference levels

Fix a finite backward interval
\(J=[\widehat t-T,\widehat t]\), and put
\(\widehat h=h(\widehat t)\), \(\widehat\ell=\ell(\widehat t)\).
Then

\[
 |h(t)-\widehat h|+|\ell(t)-\widehat\ell|
                     \leq C_T\alpha,\qquad t\in J.            \tag{WCR3.1}
\]

The constants are structural for fixed \(T\), since \(\widehat t\)
lies in a structural compact.

Indeed (WCR2.1) gives
\(h(t)\geq\widehat h-C_T\alpha\) and
\(\ell(t)\leq\widehat\ell+C_T\alpha\).
Combining these one-sided bounds with (WCR1.2)--(WCR1.3) gives

\[
 h(t)\leq\ell(t)+1+\alpha t^2
          \leq\widehat h+C_T\alpha,
\]
\[
 \ell(t)\geq h(t)-1-\alpha t^2
          \geq\widehat\ell-C_T\alpha.
\]

Thus the individual time levels cannot drift independently while
their weighted difference stays at most \(1+\alpha t^2\).

For \(\widehat t\leq t\leq0\), the favorable forward inequalities
alone give \(h(t)\leq\widehat h+C_{T_0}\alpha(t-\widehat t)\)
and \(\ell(t)\geq\widehat\ell-C_{T_0}\alpha(t-\widehat t)\).
Therefore the lower/upper range below also extends to any fixed
compact time neighborhood of \(\widehat t\) contained in \(t\leq0\).
This supplies the small later-time neighborhood needed by TVA when
\(\widehat t<0\), without asserting the reverse forward bounds.

For every \(t\in J\) and every phase point,

\[
 M\widehat\ell-C_T\alpha-M\alpha\psi_-(t,x,v)
       \leq u(t,x,v)
       \leq M\widehat h+C_T\alpha+M\alpha\psi_+(t,x,v).          \tag{WCR3.2}
\]

The two fixed central levels have separation

\[
 \Gamma_\alpha:=M(\widehat h-\widehat\ell)
                    =M(1+\alpha\widehat t^2)
                    \in[1,1+C\alpha].                        \tag{WCR3.3}
\]

Normalize by this fixed interval:

\[
          f_\alpha={u-M\widehat\ell\over\Gamma_\alpha}.
\]

It obeys the same homogeneous Pucci sandwich and has same-time
seminorm at most one. On the whole backward strip,

\[
 -C_T\alpha[1+|x|^q+|v|^q]
       \leq f_\alpha(t,x,v)
       \leq1+C_T\alpha[1+|x|^q+|v|^q].                        \tag{WCR3.4}
\]

The bounded original centers and time strip were absorbed in \(C_T\).
Here \(0<q<1\) makes the elementary bound for \(\phi_q(x-tv)\)
particularly immediate.

At the high/low points of the weighted maximizing pair,

\[
 f_\alpha(\widehat t,\widehat x,\widehat v)\geq1,\qquad
 f_\alpha(\widehat t,\widehat y,\widehat w)\leq0,                \tag{WCR3.5}
\]

and each overshoot is \(O(\alpha)\), since their penalties are
structurally bounded. These are actual same-time phase values.

## WCR4. An O(alpha) bounded-source clipping interface

Fix a compact spatial equation patch \(X\), a fixed bounded base
velocity region, and a slightly larger backward time strip on which
(WCR3.4) holds. For large \(R\), choose a structural \(K_X\) so that

\[
 a_R=K_X\alpha R^q,\qquad
 g_{\alpha,R}
       =\min\{1+a_R,\max\{-a_R,f_\alpha\}\}                    \tag{WCR4.1}
\]

leaves \(f_\alpha\) unchanged throughout the equation patch and
all receiving velocities \(|v'|\leq2R\).
For example (WCR3.4) gives this after increasing \(K_X\), uniformly
for the specified time/spatial patch.

At a fixed bounded base velocity, only receivers beyond \(2R\) are
modified. Their change is bounded by

\[
       C_X\alpha(1+|v'|^q),
\]

using (WCR3.4). Since \(q<\sigma\),

\[
  \left|\mathcal M^\pm_\sigma g_{\alpha,R}
             -\mathcal M^\pm_\sigma f_\alpha\right|
       \leq C_X\alpha R^{q-\sigma}                           \tag{WCR4.2}
\]

in the patched-test interpretation at the unchanged base points.
More precisely, Lipschitz dependence of each extremal on the
centered differences gives the displayed bound; no equality of
the two operators is asserted. Consequently the clipped function
satisfies the two-sided sandwich with source

\[
                      H_{\alpha,R}
                          =C_X\alpha R^{q-\sigma}.            \tag{WCR4.3}
\]

Apply TVA to the clipped function after subtracting its midpoint
\(1/2\). Its norm is \(1/2+a_R\), so the classical approximants,
after adding the midpoint back, lie in
\([-a_R-o(1),1+a_R+o(1)]\) on the entire velocity strip.
They have the exact original ellipticity and increment evenness,
and source at most \(H_{\alpha,R}\) on the fixed equation region.
TRC gives all required receiving-compact and weighted-tail convergence.

For fixed large \(R\), choose the approximation error \(o(\alpha)\),
and normalize the approximants' fixed interval to \([0,1]\).
Their two endpoint deficits, and their source norm, are \(O(\alpha)\).
The constants may depend on the chosen fixed \(R\) and patch but
not on the profile or \(\alpha\).

If \(\widehat t=0\) is the ancient cap, first move the two starting
values to one common negative time by continuity, with error
\(o(\alpha)\), before invoking TVA on an open time neighborhood.
The range estimate already holds on the fixed backward strip, so
the structural deficit/source bounds do not require a future-time
modulus or a positive-time extension.

The tradeoff in \(R\) is explicit: the tail source improves like
\(\alpha R^{q-\sigma}\), while the interval enlargement and initial
deficit can grow like \(\alpha R^q\). They must not both be declared
small by taking \(R\to\infty\) at fixed \(\alpha\).

## WCR5. Scope

STF alone supplied temporal compactness and a sharp same-time
seminorm. WCR adds a fixed near-\([0,1]\) range with an O(alpha)
polynomial exterior allowance on any chosen backward strip before
the WCE maximum. It therefore restores the bounded classical
near-extremal/source interface needed for actual first-jump or
same-clock receiving-record arguments.

It does not establish a uniform overlap of two original spatial
laws, a common spatial winner, or the exact target. Those remain
additional obligations.

