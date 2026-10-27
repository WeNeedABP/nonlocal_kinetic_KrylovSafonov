# Same-time sharp failure profiles and a direct temporal bridge

Date: 2026-10-27. Author: /root/viscosity_approximation.
Status: complete auxiliary reduction, author checked; separate review
requested. The all-order target remains unresolved.

This note permits a failure blowup with a normalized SAME-TIME contact.
The limit has sharp seminorm one on each time slice. Its temporal
modulus is used for compactness and need not have sharp constant one.
Consequently WCE and the controlled-contact fibre argument can be run
with zero time lag.

Inputs: NLB's weighted blowup geometry and tail bookkeeping in
near_local_weighted_holder_blowup_20261026b.md, FVO's fixed-order
stability, and ZEP1.3's relative boundary-weight refinement. The new
ingredient is a direct phase-envelope proof of time equicontinuity.
No velocity-averaging or adjoint-density estimate is used.

## STF1. Same-time geometry and phase penalties

Fix \(0<\sigma<2\), put \(p=1+\sigma\), and take
\(0<\alpha<\min(1,\sigma)\). At equal times define

\[
 \rho_0((x,v),(y,w))
       =\bigl(|v-w|^8+|x-y|^{8/p}\bigr)^{1/8}.
\]

Choose \(\alpha<q<\sigma\), and put
\(\phi_\gamma(z)=(1+|z|^2)^{\gamma/2}-1\). Use the smooth penalty

\[
 \Pi_r(x,v)=K B r^\alpha
       [\phi_q(v/r)+\phi_{q/p}(x/r^p)],\qquad r>0,              \tag{STF1.1}
\]

where \(B\) bounds the same-time seminorm and any required bounded-data
term, and \(K\) is a sufficiently large fixed constant.

If \(|u(t,x,v)-u(t,0,0)|\leq B\rho_0((x,v),0)^\alpha\), maxima of
\(u(t,x,v)-\Pi_r(x,v)\) occur in
\(|v|\leq Cr,\ |x|\leq Cr^p\). Their excess over \(u(t,0,0)\) is
between zero and \(CB r^\alpha\). The analogous minimum with
\(+\Pi_r\) has deficit at most \(CB r^\alpha\).
Indeed, after \(X=x/r^p,\ V=v/r\), the oscillation grows with
power \(\alpha\), while the penalty grows as
\(K(|V|^q+|X|^{q/p})\). Its larger growth confines every winner.
These constants are uniform for \(\alpha\leq\alpha_0<q\).

At every winning point,

\[
 |v\cdot D_x\Pi_r|+
 |\mathcal M^\pm_\sigma\Pi_r|
                  \leq CB r^{\alpha-\sigma}.                 \tag{STF1.2}
\]

The transport estimate uses \(|v|\leq Cr\) and \(p=1+\sigma\).
Only the velocity term contributes to the collision operator.
The standard centered-difference estimate for smooth growth
\(q<\sigma\), followed by scaling, gives its bound. No derivative
of a coefficient is used.

## STF2. The temporal bridge on a bounded original cylinder

Let \(u\) be a bounded classical solution, or a continuous viscosity
sandwich, on an outer kinetic cylinder, with source bound \(H\).
Suppose its same-time seminorm is at most \(A\) on a slightly smaller
closed phase cylinder at every admitted time, and its whole-velocity
strip bound is \(M\). On a fixed inner cylinder,

\[
 |u(t_1,x_0+(t_1-t_0)v_0,v_0)-u(t_0,x_0,v_0)|
 \leq C(A+M+H)|t_1-t_0|^{\alpha/\sigma}.                       \tag{STF2.1}
\]

Short increments staying in the inner cylinder are meant; the other
increments follow by boundedness.

Translate to the central free characteristic and put \(B=A+M\).
Form

\[
 m_r^+(t)=\sup_{x,v}
 \{u(t,x_0+(t-t_0)v_0+x,v_0+v)-\Pi_r(x,v)\},                  \tag{STF2.2}
\]

with the supremum over a fixed outer phase patch inside the equation
region. For small structural \(r\), the same-time bound and penalty
force winners into the central region in STF1, away from the patch
boundary. Hence

\[
 0\leq m_r^+(t)-u(t,x_0+(t-t_0)v_0,v_0)\leq CB r^\alpha.
\]

An upper scalar test for \(m_r^+\), plus \(\Pi_r\), touches the
translated original function from above at a winning phase point.
Its transport term is \(v\cdot D_x\Pi_r\).
Inside the velocity patch use this upper test. Outside it retain
the actual receiving values: their unfavorable excess above the
test is at most \(CM\), and the fixed exterior-jump rate is finite.
The upper inequality therefore gives the scalar viscosity bound

\[
                     (m_r^+)'\leq CB r^{\alpha-\sigma}+CH.     \tag{STF2.3}
\]

The additional \(CM\) tail cost is absorbed because \(r\leq1\) and
\(\alpha<\sigma\). The lower envelope gives the reverse scalar
inequality. Their one-dimensional comparison principle and the
envelope errors yield

\[
 |\Delta u|\leq CB r^\alpha+
             (CB r^{\alpha-\sigma}+CH)|t_1-t_0|.              \tag{STF2.4}
\]

Choose \(r=|t_1-t_0|^{1/\sigma}\). At a top-time cap all comparisons
are from the past. For an essential source bound in the classical
formulation, first bound the far tail absolutely. The remaining
inner extremal and transport derivative are continuous, so their
almost-everywhere inequality extends to the selected contact,
exactly as in NLB5; no source representative is evaluated there.

A same-time \(C^\alpha_{\rho_0}\) estimate thus implies a full kinetic
\(C^\alpha_\rho\) estimate on a fixed smaller cylinder. Compare along
a free characteristic, then within the earlier slice. The difference
between the one-sided transport increment and the central increment
is \((t_1-t_0)(v_1-v_0)/2\), of the correct kinetic order \(p\).
The resulting Euclidean exponent is positive, for example
\(\alpha/(1+\sigma)\).

Therefore if the exact target has no positive structural exponent
at one fixed tuple, its same-time estimate fails for every
\(0<\alpha<\min(1,\sigma)\).

## STF3. Same-time weighted blowup and the far tail

Use NLB's nested boxes and boundary weight \(b\), but replace its
pair supremum by

\[
 S_\alpha(f)=
 \sup_{\substack{z\ne z'\in\mathcal D\\t(z)=t(z')}}
 \min(b(z),b(z'))^\alpha
        {|f(z)-f(z')|\over\rho_0(z,z')^\alpha}.                \tag{STF3.1}
\]

It is finite for each classical input by individual compact derivative
bounds. Failure supplies normalized inputs
\(\|f_n\|_\infty+\|h_n\|_\infty\leq1\), with \(S_n\to\infty\).
Choose same-time pairs within \(1-\varepsilon_n\) of the supremum,
\(\varepsilon_n\downarrow0\), and put

\[
 r_n=\rho_0(z_n,z'_n),\quad
 b_n=\min(b(z_n),b(z'_n)),\quad A_n=|f_n(z_n)-f_n(z'_n)|.
\]

Then

\[
 A_n\geq(1-\varepsilon_n)S_n(r_n/b_n)^\alpha,\qquad r_n/b_n\to0.
\]

Choose a low endpoint as origin, changing sign if necessary, and use
NLB3.2's exact Galilean rescaling. Put \(R_n=c b_n/r_n\to\infty\).
The rescaled functions have a uniform same-time seminorm \(C\) on
their expanding boxes, their sources tend to zero, and

\[
 |u_n(t,x,v)-u_n(t,0,0)|
       \leq C(|v|+|x|^{1/p})^\alpha                           \tag{STF3.2}
\]

when both points are inside those boxes. Outside them, the original
whole-velocity bound is \(C/A_n\). Its far-tail contribution satisfies

\[
 e_n=C A_n^{-1}R_n^{-\sigma}
       \leq {C\over S_n}R_n^{\alpha-\sigma}\longrightarrow0.   \tag{STF3.3}
\]

No temporal oscillation estimate was used for this bound.

## STF4. Time compactness without an uncontrolled additive time function

The new issue is \(u_n(t,0,0)\), not controlled by a same-time
seminorm. Fix a compact time interval and a fixed \(r>0\).
Apply the phase envelopes with uniform coefficient \(B=C\) to
\(u_n\), maximizing over the expanding original phase box.
Equation (STF3.2) puts all winners in one fixed central phase region
for large \(n\), and the envelope error is \(Cr^\alpha\).

At fixed base points, the test dominates \(u_n\) for receivers within
a fixed multiple of \(R_n\). Beyond it, retain the original values.
The absolute tail cost consists of (STF3.3) and the polynomial test tail

\[
              C r^{\alpha-q}R_n^{q-\sigma}\longrightarrow0
                              \quad\hbox{for fixed }r.        \tag{STF4.1}
\]

Here \(q<\sigma\). The possibly large common additive value is covered
by \(C/A_n\) in (STF3.3). Thus the scalar envelope ODEs have bounds

\[
                       Cr^{\alpha-\sigma}+o_n(1),
\]

where \(o_n(1)\to0\) for every fixed \(r\).
They give local boundedness of \(u_n(t,0,0)\), since \(u_n(0,0,0)=0\),
and asymptotic time equicontinuity. For equicontinuity first choose
\(r\) with \(Cr^\alpha\) small, then \(n\) large enough for the displayed
tail errors, and then the time increment small relative to \(r^\sigma\).
This is sufficient for Arzela--Ascoli; a bound simultaneously uniform
in every \(r\) at each finite \(n\) is not needed.

The same argument around any fixed free characteristic gives joint
local equicontinuity. A subsequence therefore converges locally
uniformly on the ancient strip to a continuous \(u\).
For each fixed \(r\), pass the envelope bounds to the limit and then
optimize \(r\). This gives

\[
 |u(t,0,0)|\leq C|t|^{\alpha/\sigma},\qquad
 |u(t,x,v)|\leq
 C\bigl(|t|^{\alpha/\sigma}+|v|^\alpha+|x|^{\alpha/p}\bigr).     \tag{STF4.2}
\]

For each fixed \(t\), the optimization is legitimate on the entire
ancient limit. Constants are uniform for
\(\alpha\leq\alpha_0<q<\sigma\), although fixed-\(\alpha\)
compactness suffices to construct each profile.

## STF5. Sharp same-time limit and homogeneous viscosity equation

On every fixed normalized compact, ZEP1.3 makes each original weight
divided by \(b_n\) tend to one. Near-maximization in STF3 therefore
gives exactly

\[
 |u(t,x,v)-u(t,y,w)|\leq\rho_0((x,v),(y,w))^\alpha
                       \quad\hbox{for every }t\leq0.          \tag{STF5.1}
\]

The second normalized point has time ZERO. After a subsequence,

\[
 u(0,0,0)=0,\qquad u(0,x_*,v_*)=1,\qquad
             \rho_0((x_*,v_*),(0,0))=1.                       \tag{STF5.2}
\]

The local time bound, (STF3.2), and (STF3.3) give intermediate
velocity tails \(C(1+|w|^\alpha)\) and a vanishing exterior tail.
Since \(\alpha<\sigma\), fixed-order patched-test stability passes
both extremal inequalities:

\[
                        \mathcal M^-_\sigma u\leq Tu
                                      \leq\mathcal M^+_\sigma u.
\]

This holds on negative times with continuous trace at zero. It is
FVO's annulus/tail passage, with STF4 supplying temporal compactness.
All original kernel hypotheses and normalizations are unchanged.

## STF6. Consequence for the endpoint route

Failure of every positive exponent at a fixed tuple produces, for every
sufficiently small \(\alpha>0\), a nonconstant ancient continuous
viscosity profile with (STF4.2), sharp SAME-TIME bound (STF5.1), and
same-time normalized contact (STF5.2).

WCE only uses \(|A|\leq P\) at its selected fixed lag. With \(\tau=0\),
(STF5.1) is exactly that hypothesis, and (STF4.2) supplies the growth
needed for clipping. Thus its weighted maximum, nonnegative pair
deficit, O(alpha) ordinary point estimate, and controlled-contact
extraction all apply with the original copies at the SAME physical time.

Similarly, NPC2's far-receiver comparisons and NPC4's common-velocity
comparison then only involve equal-time values. The sharp same-time
seminorm is sufficient; the full temporal seminorm is not claimed
to be one.

This removes the fixed-time-lag issue from this route. It does not
identify the physical spatial winners or prove their overlap; that
remains an unresolved geometric obligation.

