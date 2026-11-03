# Absolute physical information work above the natural copy floor

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: complete actual sharp-family consequence of PST and HMI.
Abbreviation: NPA.

This gives a positive finite-floor parameter choice for HMI using the
PRECISE saved original-profile trace. It proves absolute physical-work
decay on a joint large-copy/sharp-profile diagonal. The positive EWR
copy heat survives and is not canceled.

## NPA1. Actual alive law and its copied risk

Take the original MRP sharp family with binary immutable label \(I\),
profile parameter \(\alpha\), and bounded initial phases on a fixed
finite physical interval \([0,T]\). Let \(\tau\) be any genuine stop
such that the alive velocity satisfies \(|V_t|\le R_*\). In particular
one may use the RFC/RVC randomized fidelity and velocity stops.
Keep the actual original future after death; the alive population is
the unnormalized restriction \(1_{\{t<\tau\}}\mu_t\).

Let \(r_\alpha^{\,H}(t,u)\) be its spatial binary Bayes risk at the
STANDARD stable copied horizon \(u\). Pointwise in the output,
\[
  r(p_0,p_1)={p_0p_1\over p_0+p_1}
\]
is nondecreasing in each argument. Since \(p_i^H\le p_i\),
\[
 r_\alpha^{\,H}(t,u)\le r_\alpha(t,u)
\]
after spatial integration. The exact global PST5.6 estimate is
\[
 \int_0^T r_\alpha(t,u)\,dt
 \le C_T\bigl\{[\log(1/u)]^{-1/2}+\sqrt\alpha\bigr\},
                  \qquad 0<u\le e^{-S_0}.
 \tag{NPA1}
\]
Its constant is uniform in \(\alpha,u\). This is the saved
ORIGINAL-law receiver argument, not a regularity assumption on the
alive posterior or a new dynamics conditioned on survival.

The risk is at most \(T/4\) after physical-time integration at every
copy width. A bounded nonnegative physical-time weight
\(0\le\omega\le1\) can be inserted throughout.

## NPA2. A uniform power-integral estimate from the exact logarithmic trace

For \(a>0,\ b>0\), and sufficiently small \(u_0\),
\[
 \int_{u_0}^{e^{-S_0}}
       u^{-1-a}[\log(1/u)]^{-b}\,du
 \le C_{a,b,S_0}\,
               u_0^{-a}[\log(1/u_0)]^{-b}.
 \tag{NPA2}
\]
To check this directly, put \(S=\log(1/u)\). On
\(S\in[S_0,S_*/2]\), the exponential \(e^{aS}\) costs at most
\(e^{aS_*/2}\) times a polynomial factor; on
\(S\in[S_*/2,S_*]\), replace \(S^{-b}\) by \(2^bS_*^{-b}\)
and integrate \(e^{aS}\). For bounded \(S_*\) enlarge the constant.

Using NPA1 below \(e^{-S_0}\) and the universal risk bound above it gives
\[
 \int_{u_0}^{\infty}u^{-1-2/\sigma}
         \int_0^T\omega(t)r_\alpha^H(t,u)\,dt\,du
 \le C_T u_0^{-2/\sigma}
        \bigl\{[\log(1/u_0)]^{-1/2}+\sqrt\alpha\bigr\}.
 \tag{NPA3}
\]
The integration to infinity is only an upper bound for the finite
copied rectangle; it introduces no physical or copied boundary
identity at infinity.

## NPA3. Choose the actual lower copy floor \(z_0=A^{-1}\)

At copy intensity \(A\), the SAME spatial observation at physical
copy horizon \(z\) is the standard observation at
\[
                     u=A^{1/(1+\sigma)}z,
\]
up to the fixed normalization already shared by HMI/PST. Take
\[
                 z_0=A^{-1},\qquad
                 u_0=A^{-\sigma/(1+\sigma)}.
 \tag{NPA4}
\]
Thus the added COPY velocity has fixed natural scale at the lower
face, \(Az_0=1\), while its position noise tends to zero.
This observation is not an assertion that the original velocity
jumps have been removed.

The HMI risk norm, with \(0\le v\le1\), obeys
\[
 \begin{split}
 \mathfrak R
 &\le C A^{-2/\sigma}
     \int_{1/A}^{H_0}z^{-1-2/\sigma}
          \int_0^T\omega(t)
             r_\alpha^H(t,A^{1/(1+\sigma)}z)\,dt\,dz\\
 &\le C A^{-2/(1+\sigma)}
       u_0^{-2/\sigma}
       \bigl\{[\log(1/u_0)]^{-1/2}+\sqrt\alpha\bigr\}\\
 &\le C_T\bigl\{(\log A)^{-1/2}+\sqrt\alpha\bigr\}.
 \end{split}
 \tag{NPA5}
\]
The powers of \(A\) cancel exactly. Here \(A\) is sufficiently large
that \(1/A<H_0\) and the PST small-copy threshold holds.

HMI9 and its bounded total heat budget now prove
\[
 \boxed{\displaystyle
 \int_{1/A}^{H_0}\!\!v(z)\int_0^T\!\omega(t)
       \int_{\mathbb R^d}
         2|\nabla b_{\alpha,A}^H
                \cdot(j_{1,\alpha,A}^H-b_{\alpha,A}^Hj_{\alpha,A}^H)|
                              \,dy\,dt\,dz
 \le C_{T,R_*}\bigl\{(\log A)^{-1/4}+\alpha^{1/4}\bigr\}.}
 \tag{NPA6}
\]
This is an ABSOLUTE physical-current estimate on the genuine alive
population. It needs no output cutoff or spatial density lower bound.
The same statement holds for the exponential rectangle weights.

For every choice \(A_\alpha\to\infty\), the right side tends to zero
as \(\alpha\to0\). In particular \(A_\alpha=\alpha^{-q}\), any
fixed \(q>0\), gives a polynomial lower copied horizon
\(z_0=\alpha^q\). The exact observed spatial scale in PST is then
\(u_0=\alpha^{q\sigma/(1+\sigma)}\), also an allowed polynomial
sharp horizon. No fixed-amplitude PST constant has been evaluated
at a growing amplitude: the observation was first rescaled to the
STANDARD copy, whose trace constant is fixed.

The same calculation bounds the lower spatial-risk face by
\(C[(\log A)^{-1/2}+\sqrt\alpha]\). It therefore also pays the
lower conditional-information face whenever the joint phase copy
has this spatial marginal, since \(0\le J\le r_X\).

## NPA4. Coherent stopped BCM mixtures

For the exact positive killed mixture
\[
                 m_\eta^H=(1-\eta)p^H+\eta q_\eta^H,
                        \qquad 0<\eta\le1/2,
\]
the deterministic-time age mass satisfies
\(\int q_\eta^H\le1\), by the true constant source compensator.
Evaluate its squared prediction loss using the ORIGINAL full-law
posterior. The ordinary alive contribution is at most the full
risk; the age contribution costs at most its mass. Bayes optimality
therefore yields
\[
         \int_0^T r_{m_\eta^H}(t,u)\,dt
                     \le\int_0^T r_\alpha(t,u)\,dt+\eta T.
 \tag{NPA7}
\]
No posterior of \(q_\eta^H\) has been substituted for an original one.
The mixture has mass at most one and the same bounded alive velocity
support. Repeating NPA3--6 gives the uniform-in-\(A,\eta\) estimate
\[
       \int_{1/A}^{H_0}v\int_0^T\omega\int
                         |\mathcal W_{\rm phys,density}^{m_\eta^H}|
 \le C_{T,R_*}\bigl\{(\log A)^{-1/4}
                            +\alpha^{1/4}+\sqrt\eta\bigr\}.
 \tag{NPA8}
\]
The true surviving POSTbirth, deterministic age death, PRE-weight
true POSTdeath and source-caused immediate-death cancellation stay
exactly as in RFC/KCT. The estimate is for the population's own
physical current, not an identification with an old RHF gauge.

## NPA5. Why the full EWR heat does not vanish with this estimate

The exact current decomposition is still
\[
                    \mathcal W_{\rm EWR}
                      =\mathcal W_{\rm phys}+\mathcal H_z,
                      \qquad \mathcal H_z\ge0.
\]
NPA6 controls only the first term. At the lower face \(z=1/A\),
the spatial risk tends to zero in the joint sharp/large-\(A\) limit.
For any fixed \(z>0\), large-\(A\) spatial copying instead erases
the physical initial-label distinction.

For example, for the alive bounded-initial population, its physical
positions stay in one common compact. If its surviving color masses
are \(m_0(t),m_1(t)\), then the large-copy limit at fixed \(z>0\) is
\[
                         E^H(t,z)
                     \longrightarrow {m_1(t)^2\over m_0(t)+m_1(t)}.
\]
This is the ordinary stable translation-continuity argument on a
compact set of latent shifts. Meanwhile its lower-face information
is \(m_1(t)\) up to the risk paid above. Thus the copy heat retains
the positive difference
\[
                   {m_0(t)m_1(t)\over m_0(t)+m_1(t)}.
\]
For balanced initial colors and death probability at most
\(\delta\ll1\), this is \(1/4+O(\delta)\). A bounded continuous
copy weight with \(v(0)=1\) preserves that limiting heat mass.
The exact same conclusion follows from LCA's complete face ledger;
no source term is deleted to infer it.

Consequently NPA strengthens the statement that the large-copy
ledger is carried by copy heat: its physical part can be made
small in ABSOLUTE value on the stated actual diagonal. It does not
turn the positive heat into a favorable error, prove a covariance
current upper sign, or resolve the unrestricted target.

Exact sources:
HMI `pairing_heat_aware_information_multiplier.md`,
`6287d13e4f54930c171fdb519805f111a9e217bc`, with REQUIRED
`pairing_heat_multiplier_weight_scope.md`,
`96fae359c688b435f451bd8a32c64140b7a6e835`;
PST `../2026-11-02-evening/copy_original_profile_spatial_trace_poisson.md`,
`3bbea01809952f61915f6758eaa86d7ff5164f93`;
RFC `pairing_randomized_fidelity_continuous_clock_transfer.md`,
`5f5d0ffd7dba356623fee72f2c4e773e7ca0dc2d`;
KCT `alternative_stopped_broad_mixture_copy_current_transfer.md`,
`e2deac5b94b709d4e98cdf6826e0b44f1d364d1e`;
LCA `root_large_copy_current_asymptotic.md`,
`a65d9e5a73d3e7e3f0c0fa7614578907adf795ec`.
