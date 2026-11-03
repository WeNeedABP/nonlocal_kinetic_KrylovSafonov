# A heat-aware bound for the actual physical information current

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: exact positive-copy inequality and conditional integrated criterion.
Abbreviation: HMI.

This is a further payment of the CIG multiplier at the SAME actual
observation. It does not identify the RHF work with EWR, and it does not
give a favorable sign for the nonnegative copy heat. Its remaining
premise is a specific power-weighted copied-risk bound. The inherited
logarithmic spatial traces do not establish that premise.

## HMI1. One actual positive population and a nested copy

At each physical time \(t\) let \(\mu_t\) be a finite positive law on
\((I,X,V)\), with \(I\in\{0,1\}\), mass at most \(M\), and
\(|V|\le R_*\). It can be the actual RFC/RVC alive law or its coherent
positive BCM mixture. This statement does not change any physical
future, source clock or conditional row. In dimension \(d\), use a
centered isotropic stable position copy, independent of the entire
physical history, with characteristic exponent
\[
       a(z)|\xi|^\sigma,\qquad
       a(z)=c_\sigma A z^{1+\sigma},\qquad
       \ell_z=a(z)^{1/\sigma}.
 \tag{HMI1}
\]
The relative score bound is
\[
                       |\nabla\log k_\ell|\le C/\ell.
 \tag{HMI2}
\]
PSD/DNT give this bound for the matched stable kernel.

For a fixed \(z>0\), put
\(\vartheta=2^{-1/(1+\sigma)}\). Construct two independent
position noises of exponent \(a(z)/2\), and observe successively
\[
                  Y_-=X+G_-,\qquad Y=Y_-+G_+.
\]
Thus \(Y_-\) has copy parameter \(\vartheta z\), while \(Y\)
has parameter \(z\). This is an auxiliary coupling of two observations
of the SAME \(\mu_t\); the physical process is untouched.

Write \(p_-,b_-\) and \(p,b\) for the corresponding total densities
and binary posteriors. Let
\[
 E(t,z)=\int p(t,y,z)b(t,y,z)^2\,dy,\qquad
 r(t,z)=m_1(t)-E(t,z),
 \tag{HMI3}
\]
where \(m_1(t)=\mu_t\{I=1\}\). Subprobabilities cause no difficulty:
all conditional formulas below may be checked after normalizing by
the actual total mass and then multiplying back.

## HMI2. A copied-gradient estimate paid by an actual heat increment

The Markov chain \((I,X,V)\longrightarrow Y_-\longrightarrow Y\)
implies
\[
       b(Y)=\mathbb E[b_-(Y_-)\mid Y],
\]
and exact conditional variance gives
\[
 \int p(y)\mathbb E[(b_-(Y_-)-b(y))^2\mid Y=y]\,dy
                  =E(t,\vartheta z)-E(t,z).
 \tag{HMI4}
\]
Differentiate the final copy kernel, rather than the physical law:
\[
 \nabla b(y)
   =\mathbb E\!\left[
       (b_-(Y_-)-b(y))
          \nabla\log k_{\ell_{\vartheta z}}(y-Y_-)
                         \,\middle|\,Y=y\right].
\]
The global relative score bound and conditional Cauchy--Schwarz
therefore yield
\[
 \int p(t,y,z)|\nabla b(t,y,z)|^2\,dy
 \le C\ell_z^{-2}
                   [E(t,\vartheta z)-E(t,z)].
 \tag{HMI5}
\]
All derivatives are derivatives of a fixed positive copy. No derivative
of the original continuous MRP profile or of a physical decoder is used.
The factor \(2^{1/\sigma}\) in the half-copy width is absorbed into the
structural constant.

Set \(j=\mathbb E[V\delta_Y]\) and
\(j_1=\mathbb E[IV\delta_Y]\). The actual physical information current is
\[
 \mathcal W_{\rm phys}(t,z)
       =2\int\nabla b\cdot(j_1-bj)\,dy .
\]
Since
\[
  j_1-bj=p\,\operatorname{Cov}(I,V\mid Y),\qquad
  |\operatorname{Cov}(I,V\mid Y)|^2
       \le R_*^2 b(1-b),
\]
HMI5 proves the ABSOLUTE spatial-current bound
\[
 \begin{split}
 \int 2|\nabla b\cdot(j_1-bj)|\,dy
 &\le {C R_*\over\ell_z}
       \bigl\{r(t,z)
           [E(t,\vartheta z)-E(t,z)]\bigr\}^{1/2}\\
 &= {C R_*\over\ell_z}
       \bigl\{r(t,z)
           [r(t,z)-r(t,\vartheta z)]\bigr\}^{1/2}.
 \end{split}
 \tag{HMI6}
\]
This uses no lower output density, covariance lower bound, spatial
support bound or spatial cutoff. It is an estimate for the actual
common posterior; it is not a bound for an unrelated finite current.

## HMI3. Physical-time averaging and exact copy heat

Take any bounded nonnegative physical-time weight \(\omega\) supported
in a finite interval \(J\), and define
\[
 R(z)=\int_J\omega(t)r(t,z)\,dt,\qquad
 H(z)=\int_J\omega(t)\mathcal H_z(t,z)\,dt,
\]
where the genuine stable-copy perspective identity gives
\[
           \mathcal H_z(t,z)=-\partial_z E(t,z)\ge0.
\]
Physical sources may be nonconservative or singular in physical time.
They do not enter this derivative: the physical population at \(t\)
is held fixed while only its independent copy is varied.

By Tonelli and the exact semigroup entropy identity,
\[
              R(z)-R(\vartheta z)
                         =\int_{\vartheta z}^{z}H(s)\,ds.
 \tag{HMI7}
\]
Applying Cauchy--Schwarz in physical time to HMI6 yields
\[
 \int_J\omega(t)\!\int
        2|\nabla b\cdot(j_1-bj)|\,dy\,dt
 \le {C R_*\over\ell_z}
        \left\{R(z)\int_{\vartheta z}^{z}H(s)\,ds\right\}^{1/2}.
 \tag{HMI8}
\]
The same \(\omega\) occurs in both factors. No posterior at a
different physical time has been substituted.

For \(0<z_0<H_0\), multiply by a nonnegative decreasing copy weight
\(v(z)\), for example \(e^{-az}\), and integrate. Another
Cauchy--Schwarz inequality, followed by Fubini, gives
\[
 \begin{split}
 &\int_{z_0}^{H_0}\!\!v(z)
     \int_J\omega(t)\!\int
        2|\nabla b\cdot(j_1-bj)|\,dy\,dt\,dz\\
 &\quad\le C R_*
 \left\{\int_{z_0}^{H_0}
            v(z)\,z\,\ell_z^{-2}R(z)\,dz\right\}^{1/2}
 \left\{\int_{\vartheta z_0}^{H_0}v(s)H(s)\,ds\right\}^{1/2}.
 \end{split}
 \tag{HMI9}
\]
Indeed, for the second Cauchy--Schwarz factor,
\[
 \int_{z_0}^{H_0}{v(z)\over z}
       \int_{\vartheta z}^{z}H(s)\,ds\,dz
 \le\log(1/\vartheta)
          \int_{\vartheta z_0}^{H_0}v(s)H(s)\,ds,
\]
because the allowed \(z\)'s lie between \(s\) and \(s/\vartheta\)
and \(v(z)\le v(s)\). This proves the displayed constants and
lower-copy interval without deleting a face.

## HMI4. The exact remaining power-weighted risk debt

For the matched kinetic copy,
\[
 z\ell_z^{-2}
             =C_\sigma A^{-2/\sigma}z^{-1-2/\sigma}.
 \tag{HMI10}
\]
Thus HMI9 pays the physical multiplier if one can control the actual
risk norm
\[
       \mathfrak R(z_0,H_0)
          =A^{-2/\sigma}\int_{z_0}^{H_0}
                          v(z)z^{-1-2/\sigma}R(z)\,dz .
 \tag{HMI11}
\]
For example, \(R(z)\le\varepsilon^2 z^{2/\sigma+\delta}\)
with \(\delta>0\) gives a finite lower-copy bound of order
\(C\varepsilon^2 A^{-2/\sigma}H_0^\delta/\delta\).
If only \(R(z)\le\varepsilon^2\) is known above a positive
floor \(z_0\), the exact price is
\[
       \mathfrak R(z_0,H_0)
                    \le C\varepsilon^2A^{-2/\sigma}z_0^{-2/\sigma}.
 \tag{HMI12}
\]
After taking the square root this is the same inverse-copy
power \(A^{-1/\sigma}z_0^{-1/\sigma}\) seen in DMP11.

The total unweighted heat factor is at most
\[
             \int_0^{H_0}H(s)\,ds
                         \le {M\over4}\int_J\omega(t)\,dt.
 \tag{HMI13}
\]
At each physical time this follows from
\(E(t,0)\le m_1(t)\) and
\(E(t,H_0)\ge m_1(t)^2/m(t)\), with zero-mass convention.
It remains a POSITIVE factor. In particular HMI9 does not produce
a negative current that cancels the copy heat.

A logarithmic bound on \(R(z)\), or its vanishing without a rate,
does not establish HMI11 uniformly as \(z_0\downarrow0\).
This is a logical insufficiency of those estimates, not a construction
of a sharp actual family violating HMI11. The bound is sufficient,
not necessary; separated supports can give a much smaller actual
current than this global relative-score estimate predicts.

## HMI5. Source ledger and scope

For a genuine alive population with actual source \(s=(s_0,s_1)\),
the fixed-copy perspective identity is still
\[
 \partial_t E
    =\mathcal W_{\rm phys}
       +\Phi_b(s),\qquad
 \Phi_b(s)=\int[2b\,s_1-b^2(s_0+s_1)].
\]
All actual PRE-weight/POST-phase death conventions and source-caused
immediate deaths are precisely those of RFC/KCT. HMI estimates the
ordinary \(dt\)-density of the physical current only; it neither
changes \(\Phi_b(s)\) nor bounds a singular source multiplier by
an ordinary-time estimate.

In the directed EWR balance one must still use
\[
                 \mathcal W_{\rm EWR}
                       =\mathcal W_{\rm phys}+\mathcal H_z.
\]
Consequently every physical/copy boundary face and the positive
heat remain in the complete ledger. A Young inequality applied to
HMI9 gives an UPPER bound involving a positive multiple of the heat,
not a favorable upper sign for the total EWR current.

HMI supplies a quantitative route from an adequate ACTUAL copied-risk
estimate to a paid physical multiplier. Neither RVC normality,
FVP/WPD covariance floors nor the inherited logarithmic risk traces
currently provides HMI11 in the needed joint sharp-family limits.

Exact dependencies:
CIG `pairing_colored_cdf_information_gauge_and_multiplier.md`,
`41e433c88a08cf0c184bf3f521703b0fc880d488`, with REQUIRED CIS
`pairing_information_calibration_current_and_compact_scope.md`,
`332df23aa044844b605e5bd3d0b8b9e1ff1ba6ea`;
DMP `pairing_density_sensitive_multiplier_payment.md`,
`0cbcbb56ffc6e7fc728ed42a46f85c3e258007d8`, with range companion
`pairing_multiplier_copy_range_scope.md`,
`d63501d781da671fcba4480a1727bbc7444aeb3e`;
PSD `alternative_pointwise_source_decoder_and_relative_copy.md`,
`04fdc67572e5be662960468a7ecfe35b4db82a0d`;
DNT `root_all_dimensional_source_tail_necessity.md`,
`b03474f06ad209e237b2ab54cdbfab64bd58df4a`;
RFC `pairing_randomized_fidelity_continuous_clock_transfer.md`,
`5f5d0ffd7dba356623fee72f2c4e773e7ca0dc2d`;
KCT `alternative_stopped_broad_mixture_copy_current_transfer.md`,
`e2deac5b94b709d4e98cdf6826e0b44f1d364d1e`.
