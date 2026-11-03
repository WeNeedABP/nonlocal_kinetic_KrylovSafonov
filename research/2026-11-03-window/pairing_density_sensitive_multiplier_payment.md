# A density-sensitive bound for the physical information multiplier

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: complete positive-copy inequality and conditional scale criterion.

PIG shows why inverse covariance cannot remove \(1/p\). There is
nevertheless a direct payment that uses the actual determinant's
two density factors. It requires a QUANTITATIVE smallness of the
source-corrected CDF work, beyond its bounded variation. No such
smallness is inferred from RVC or WPD here.

## DMP1. Exact positive-copy data and corrected work

Use CIG's scalar physical-velocity observation of any genuine
stopped population, including the coherent RFC/RVC mixtures.
Assume the alive departure velocities satisfy \(|V|\le R_*\),
the alive positions satisfy \(|X|\le X_*\), and its total mass
is at most \(M\) at every time in a fixed finite interval \(J\).

The position bound is automatic for the actual bounded-initial
RVC law before its genuine velocity stop. No bound is imposed
on the death's overshooting velocity; it remains in the actual
source measure.

At spatial copy width \(\ell>0\), define the actual densities and
fluxes \(p_i,j_i\), total \(p,j\), posterior \(b=p_1/p\), and
\[
                         d=pj_1-jp_1 .
\]
Use a positive heavy kernel satisfying PSD1, of tail exponent
\(\beta>0\), with
\[
 |\partial_y\log k_\ell|\le C/\ell,\qquad
 |\partial_y^2\log k_\ell(y)|\le C/|y|^2
                         \quad(|y|\ge2\ell).
 \tag{DMP1}
\]
These follow from the relative first/second derivative and
two-sided tail bounds in PSD1. The matched stable copy has
\(\beta=\sigma\), by DNT's derivative reconstruction.

At this FIXED positive copy, let
\[
 \Xi_\ell=\Omega_{F,1,\ell}-\mathcal S_{G,1,\ell}
\]
be the source-corrected whole CDF work of CIG5--7. Its exact
physical density is \(d\,dt\,dy\). The source term is the actual
cumulative source product in the same observation; it is not
a separately guessed zero-observation product.

For \(Q>0\), put
\[
 \Delta_\ell(Q)
    =\int_J\int_{|y|\le Q}|d(t,y)|\,dy\,dt .
 \tag{DMP2}
\]
Equivalently this is the variation of \(\Xi_\ell\) on the image
of that physical region under its OWN chart. The change of
variables removes the chart determinant. Both definitions use
the same actual copied law.

## DMP2. The density factors pay low-density outputs on a compact

When both colors have positive mass, let
\(\bar v_i=j_i/p_i\). Then
\[
 d=p_0p_1(\bar v_1-\bar v_0),\qquad
 |d|\le2R_*p_0p_1\le(R_*/2)p^2 .
 \tag{DMP3}
\]
The identities extend with value zero if a color is absent.
Consequently
\[
                       \frac{|d|}{p}
                            \le\sqrt{(R_*/2)|d|}.
\]
The relative copy score gives
\[
 b_y=b(1-b)
        [\partial_y\log p_1-\partial_y\log p_0],
 \qquad |b_y|\le C/\ell .
\]
Thus the physical information density satisfies pointwise
\[
 \left|2b_y\frac d p\right|
                \le \frac{C\sqrt{R_*}}{\ell}\sqrt{|d|}.
 \tag{DMP4}
\]
Cauchy--Schwarz on the fixed time/output region proves
\[
 \int_J\int_{|y|\le Q}
       |2b_y(j_1-bj)|\,dy\,dt
 \le \frac{C\sqrt{R_*\,|J|\,Q}}{\ell}
                          \Delta_\ell(Q)^{1/2}.
 \tag{DMP5}
\]
This bound assumes no lower density, no covariance lower bound,
and no smoothness of a physical label function. It uses the
ACTUAL common-posterior determinant, whose magnitude is at most
a constant times \(p^2\). An arbitrary unrelated finite current
would not satisfy DMP3.

The same estimate can be viewed as a density truncation. On
\(p\ge\delta\), the multiplier is at most \(C/(\ell\delta)\);
on \(p<\delta\), DMP3 bounds the information density by
\(C R_*p/\ell\). Optimizing the resulting two terms gives DMP5.
The square-root formulation records the stronger direct proof.

## DMP3. A paid far-output tail

Take \(Q\ge2X_*+2\) and \(0<\ell\le1\). At \(|y|>Q\),
DMP1 and the fixed latent-position support imply
\[
 |\partial_y\log k_\ell(y-X)
           -\partial_y\log k_\ell(y)|
                         \le C X_*/|y|^2 .
\]
Each color's observed score is an average of the left-hand
kernel score under its actual posterior. Subtracting the common
unshifted score gives
\[
                    |b_y|\le C X_*/|y|^2 .
\]
Also \(|j_1-bj|\le2R_*p\), and the heavy copy tail gives
\[
       p(t,y)\le C M\ell^\beta |y|^{-1-\beta}.
\]
Therefore
\[
 \int_J\int_{|y|>Q}|2b_y(j_1-bj)|\,dy\,dt
   \le C R_*X_*M|J|\,\ell^\beta Q^{-\beta-2}.
 \tag{DMP6}
\]
Replacing \(X_*\) by \(1+X_*\) avoids an unnecessary zero-radius
special case. This is a full absolute-current tail bound.
No spatial boundary is silently discarded.

Combining DMP5--6 yields the global physical-current estimate
\[
 \begin{split}
 \int_J|\mathcal W_{\rm phys}(t,\ell)|\,dt
 &\le\int_J\int_{\mathbb R}|2b_y(j_1-bj)|\,dy\,dt\\
 &\le C_Q\ell^{-1}\Delta_\ell(Q)^{1/2}
                  +C\ell^\beta Q^{-\beta-2}.
 \end{split} \tag{DMP7}
\]
Here \(Q\) is a retained genuine output cutoff, and every constant
records the fixed position, velocity, mass and time bounds.

In particular a bound
\(\Delta_\ell(Q)=o(\ell^2)\) on each fixed sufficiently large
output compact pays the physical multiplier there; DMP6 pays its
far tail. A merely uniform finite bound for \(\Delta_\ell\)
does not supply that rate.

## DMP4. What a scale-integrated estimate would actually require

For the matched kinetic stable copy,
\[
             \ell_z=c_\sigma A^{1/\sigma}z^{1+1/\sigma}.
\]
At a fixed retained output compact suppose one has the EXTRA
quantitative estimate
\[
               \Delta_{\ell_z}(Q)
                       \le \varepsilon^2\ell_z^{2q},
                    \qquad 0<z\le H_0.
 \tag{DMP8}
\]
Then DMP7 gives an integrable lower-copy physical current whenever
\[
                              q>\frac1{1+\sigma}.
 \tag{DMP9}
\]
Indeed its compact term integrates
\(\varepsilon\ell_z^{q-1}\), whose exponent in \(z\) is
\((1+1/\sigma)(q-1)>-1\). The far-output term integrates
\(O(Az^{1+\sigma})\). Explicitly, with \(Q\) fixed,
\[
 \int_0^{H_0}\!\!\int_J|\mathcal W_{\rm phys}(t,z)|\,dt\,dz
 \le C_{q,Q}\varepsilon A^{(q-1)/\sigma}
       H_0^{\,1+(1+1/\sigma)(q-1)}
        +C_Q A H_0^{\sigma+2}.
 \tag{DMP10}
\]
The constants include the exact fixed scale normalization.
This is a conditional criterion, not an estimate proved for
the unrestricted actual family.

There is also a useful explicit finite-floor price. If only
\(\Delta_{\ell_z}(Q)\le\varepsilon^2\) is known on
\(z_0\le z\le H_0\), the compact term is bounded by
\[
                      C_Q\varepsilon A^{-1/\sigma}
                                               z_0^{-1/\sigma}.
 \tag{DMP11}
\]
Thus a profile-dependent work error must beat this displayed
inverse-copy power before that argument passes to a sharp
lower-copy sequence. No logarithmic risk trace is silently
declared sufficient for it.

## DMP5. Source and heat obligations remain exact

DMP controls the pairing of the source-CORRECTED determinant
work. The actual total CDF work also includes its cumulative
source term. It must be subtracted as in CIG7 or paid in the
complete source ledger; neither term may be omitted merely
because its unmultiplied variation is finite.

The full EWR current is still
\[
                    \mathcal W_{\rm EWR}
                         =\mathcal W_{\rm phys}+\mathcal H_z,
                   \qquad \mathcal H_z=-\partial_z E\ge0 .
\]
DMP estimates no negative quantity that cancels \(\mathcal H_z\).
All true physical/copy faces and sources remain in the directed
information identity.

The positive result is a precise, density-sensitive way to pay
the nonlinear physical multiplier IF an adequate quantitative
work estimate is supplied. RVC proves bounded normal work and
canonical transfer, while WPD/RDP prove covariance information;
neither theorem currently proves DMP8 or its finite-floor
smallness requirement. Establishing such an estimate, with the
correct sources and full copy heat, remains a concrete research
obligation.

Exact sources:
CIG `pairing_colored_cdf_information_gauge_and_multiplier.md`,
`41e433c88a08cf0c184bf3f521703b0fc880d488`,
with CIS `pairing_information_calibration_current_and_compact_scope.md`,
`332df23aa044844b605e5bd3d0b8b9e1ff1ba6ea`;
PSD `alternative_pointwise_source_decoder_and_relative_copy.md`,
`04fdc67572e5be662960468a7ecfe35b4db82a0d`;
DNT `root_all_dimensional_source_tail_necessity.md`,
`b03474f06ad209e237b2ab54cdbfab64bd58df4a`;
RVC `pairing_randomized_fixed_velocity_binary_work.md`,
`0bdf8fe8a4b11ce565e1f8fc5d3025048f9b0b64`.
