# A coefficient can use its own active mark radii at every base

**RMO29 v1, 18 November 2026.** This strengthens TLO29 by moving the
angular and radial integration *inside* the bound uniform over phase
bases. The exceptional marks can now occupy different radii at every
position and velocity. It also gives a direct classical passage by
mollifying the supplied coefficient rather than optimizing a new
row over a family of coupled radial constraints.

Use TLO29's definitions of \(m(t,w),\sigma,k_\sigma\).
For a multiplier \(a(w)\) at time \(t\), write
\[
 V_{t,h}(a)=
 \int_\mathbb R k_\sigma(l)\fint_{\mathbb S^{d-1}}
    {|a(h^{1/\sigma}e^l\omega)-m(t,h^{1/\sigma}e^l\omega)|
      \over\Lambda}\,d\omega\,dl .
\]
Suppose there is a deterministic nonnegative measurable \(H(t,h)\)
such that \(V_{t,h}(q(t,x,v,\cdot))\le H(t,h)\) for every
equation base and every \(h>0\). A common null set of physical times
can be discarded. On the original finite time strip extend the
multiplier by its reference for times outside, with zero variation.
Assume for all centers \(T\), both signs, and \(0<h_0<h_1\),
\[
          \int_{h_0}^{h_1} H(T\pm h,h)\frac{dh}{h}
               \le M+\eta_*\log(h_1/h_0).                            \tag{1}
\]
Here \(\eta_*>0\) is TLO29's structural threshold. The same classical
Hölder and projected occupation conclusions of TLO29 follow, with the
same dependencies, including the strong buffered spatial \(L^2\) bound
in \(d=1\). For the probabilistic assertion require the displayed
variation bound for the actual predictable row almost everywhere in
ordinary time, uniformly in \(h\) (or jointly with a single null set).
There is no small pointwise upper bound on an individual mark defect.

For instance, let \(\psi(t,x,v)\) be arbitrary measurable. Allow a
full two-sided perturbation of \(m(t,w)\), within the given stable
bounds, on
\[
             |\log |w|-\psi(t,x,v)|\le\delta
\]
and zero perturbation elsewhere. Retain increment-evenness. At each
base its active interval in \(l\) has length \(2\delta\),
and \(\|k_\sigma\|_\infty=1\). Consequently \(H=2\delta\) works
at every \(h\). If \(2\delta\le\eta_*\), (1) holds with \(M=0\).
The center of that interval may sweep through every velocity radius
as the base varies, precluding a common small pointwise radial
envelope for these variations. The proof also admits arbitrary
measurable patterns of active marks with the given integrated
variation budget.

## Supremum over output centers for any existing law

The test and global-in-center estimate TLO29 (3) hold unchanged.
On \(|w|\le Ah^{1/\sigma}\), bound the generator difference at each
actual sender by its value of \(P_s\) times
\(C_A\Lambda V_{s,h}(q_s)/h\). This follows from the full radial
change of variables defining \(V\); the uniform bound over source
bases is taken **after** integration of the physical mark magnitude
and angle. Thus expectation costs at most
\(C_A\Lambda H(s,h)U(s)/h\). The larger shifts still cost at most
\(C\Lambda A^{-\sigma}U(s)/h\) after the supremum over common
reference output centers. Equation (1) now gives precisely TLO29
(4) with the same choices of \(A,\eta_*,\zeta\). All the stopped
signed Duhamel, Fourier, and near-start PO steps in its §§2–3
therefore apply to the actual full row.

## Classical comparison for joint radial constraints

Fix one comparison scale, one normalized classical solution and
CB7b's velocity cutoff \(G\). It is defined with uniform margins
around the compact comparison region. After the essential clipping
and choice of sign, \(TG\ge L_qG\) for almost every base in a
slightly larger interior region. At the senders in question \(G\)
equals the normalized supersolution, and at other velocities the
nonnegative velocity cutoff can only decrease its receiving values.
Use CB7's classical local \(C^1_{t,x},C^2_v\) convention or its
uniform small-increment substitute; all quantities here refer to
this fixed classical input.

At fixed physical time mollify the **given coefficient** in its
\(2d\) phase base only:
\[
   q_\varepsilon(t,\zeta,w)
        =\int \rho_\varepsilon(\zeta-\zeta')q(t,\zeta',w)d\zeta',
          \qquad \zeta=(x,v).
\]
Use a compactly supported nonnegative probability mollifier with
radius \(\varepsilon\), smaller than the interior margin. Extend
the row by \(m\) outside the region where it was supplied. Ellipticity
and evenness are preserved. For each \(t,h\), convexity of the
absolute value and independence of the reference \(m(t,w)\) from
the phase give
\(V_{t,h}(q_\varepsilon(t,\zeta,\cdot))\le H(t,h)\).
Unlike a separate optimization at each radius, this preserves the
constraint coupling all mark radii.

Put \(D_{\zeta}(w)=\delta_w^2G(t,\zeta)\), with the velocity shifts at
fixed time and position. On the fixed smaller comparison compact,
\[
 \omega(\varepsilon)=
 \sup_{\substack{t,\ |\zeta-\zeta'|\le\varepsilon\\
                    \text{in the comparison neighborhoods}}}
 \left\{|TG(t,\zeta)-TG(t,\zeta')|
       +\tfrac{\Lambda}{2}\int|D_{\zeta}(w)-D_{\zeta'}(w)|\,d\nu
 \right\}\longrightarrow0 .
\]
Indeed the kinetic derivative is uniformly continuous there.
For the integral first localize radii to a compact annulus and
use uniform continuity of the cut-off receiving values on compact
positions and velocities. Near zero apply the common classical
Hessian bound and integrability of \(|w|^2d\nu\), or the stipulated
uniform small-increment bound at both bases. Boundedness of \(G\)
and integrability of the outer intensity control the far remainder.
These estimates involve no continuity of the original row in
any variable.

Outside one deterministic null set of times \(TG(t,\zeta')\ge
L_{q(t,\zeta')}G(t,\zeta')\) for almost every \(\zeta'\).
Average that inequality over \(\rho_\varepsilon(\zeta-\zeta')d\zeta'\).
The preceding estimate for the **test input**, used with the same
actual marks \(w\) throughout, gives
\[
              TG(t,\zeta)-L_{q_\varepsilon(t,\zeta)}G(t,\zeta)
                     \ge -\omega(\varepsilon)
\]
at every base of the smaller comparison compact for these times.
Time-exceptional values have no contribution to the stopped
ordinary-time drift integral for any starting state or time.

Finally set the inner physical row on \(|w|<\delta_0\) to \(m(t,w)\).
This is a contraction of \(V_{t,h}\) for every \(h\), and costs
at most another \(o_{\delta_0}(1)\) in the generator of this fixed
test. Outside the region of comparison also use \(m\). The finite
interlaced construction in TLO29 now produces the actual independent
additive inner driver and finitely many large proposals with the
required full-row restart and real exit. Add the deterministic
linear-time correction with slope
\(\omega(\varepsilon)+o_{\delta_0}(1)\) to obtain the stopped
supersolution, with the harmless nonnegative time offset as in CB7.
The PO bound is uniform in both artificial parameters. Send them
to zero on this comparison scale. Kinetic rescaling and reversal
preserve (1) by changing \(h\) to the corresponding physical age;
the CB2–CB6 oscillation comparison and NB2 full-tail iteration
therefore give the target's interior conclusion on this proper
class. The convolution is an auxiliary coefficient construction
used inside the classical proof and is never applied to a claimed
solution of a changed equation.

Dependencies: TLO29 v1 24667c85823f7419e0e5dab392295388832312e9,
SPK29 v1 f8a562a19145681079b7d8df9257dab9020c3e22, and CB7 audit
459c2645d03de762cdd828034494921b31aad6ec. The unrestricted target
does not impose a bound on the variation \(V_{t,h}\).
