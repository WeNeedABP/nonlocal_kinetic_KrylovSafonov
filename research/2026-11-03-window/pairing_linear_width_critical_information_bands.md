# A genuine critical spatial-copy band estimate from the alive trace

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: complete auxiliary estimate in an explicitly different copy scale.
Abbreviation: LCB.

BAT and the actual half-copy identity now pay a critical \(1/h\)
physical-current band for the independent spatial copy of WIDTH \(h\).
This removes neither the positive copy heat nor the change-of-variable
weight needed for the ORIGINAL kinetic-copy rectangle. The distinction
is calculated below.

## LCB1. Actual ordinary alive law and linear spatial width

Retain BAT's ordinary alive population of the unchanged original
sharp law, with \(|V|\le L\) while alive. At every physical time
observe
\[
                         Y_h=X+hG,
\]
where \(G\) is a standard isotropic \(\sigma\)-stable spatial variable
independent of the entire physical history. Its stable noise time
is proportional to \(h^\sigma\). This is precisely inside BAT's
allowed wedge; there is no ballistic shear in this note.

Let \(p_h,b_h,j_h,j_{1,h}\) be this actual population's densities,
posterior and physical fluxes. For \(0\le\omega(t)\le1\) on \([0,T]\),
put
\[
 f_\alpha(S)
   =\int_0^T\omega(t)r_H(t,e^{-S})\,dt,\qquad S=\log(1/h).
\]
Because the alive population is fixed while only its independent
stable copy varies, \(f_\alpha\) is nonincreasing. BAT gives
\[
       f_\alpha(S)\le C_L F(S),\qquad
       S_0\le S\le c_*/\alpha,\qquad
       F(S)={\log(e+S)\over S\log\log(e^e+S)}.
 \tag{LCB1}
\]
This is a global subprobability risk bound, not a conditional
velocity-information quantity.

## LCB2. The actual dyadic decrement is a spatial one

Splitting the stable copy into two independent half-intensity copies
changes its WIDTH from \(h\) to \(\theta h\), where
\[
                    \theta=2^{-1/\sigma},\qquad
                    q=\log(1/\theta).
\]
HMI's conditional-variance proof, now with width \(h\), gives
\[
 \int_0^T\omega(t)\int
          2|\nabla b_h\cdot(j_{1,h}-b_hj_h)|\,dy\,dt
 \le {C L\over h}
       \{f_\alpha(S)[f_\alpha(S)-f_\alpha(S+q)]\}^{1/2}.
 \tag{LCB2}
\]
Both terms in the bracket are risks of the SAME spatial observation
semigroup. No hidden velocity posterior is identified with a
spatial decrement. The \(1/h\) factor is exactly the relative
score of the linear-width spatial kernel.

For any \(S\ge S_0\), Cauchy--Schwarz and monotonicity give
\[
 \begin{split}
 \int_S^{2S}
    \{f_\alpha(s)[f_\alpha(s)-f_\alpha(s+q)]\}^{1/2}\,ds
 &\le
   \left(\int_S^{2S}f_\alpha(s)\,ds\right)^{1/2}
   \left(\int_S^{2S}[f_\alpha(s)-f_\alpha(s+q)]\,ds\right)^{1/2}\\
 &\le \sqrt{qS}\,f_\alpha(S).
 \end{split}
 \tag{LCB3}
\]
The second integral is at most \(q f_\alpha(S)\): the two shifted
intervals cancel except for their endpoint pieces, and the final
piece has a favorable sign. A truncated final band obeys the same
bound. Only the value at the band's left endpoint needs LCB1.

Thus on every retained logarithmic band with \(2S\le c_*/\alpha\),
\[
 \int_{e^{-2S}}^{e^{-S}}\int_0^T\omega(t)\int
              2|\nabla b_h\cdot(j_{1,h}-b_hj_h)|\,dy\,dt\,dh
                         \le C_L\sqrt S\,F(S).
 \tag{LCB4}
\]
The corresponding truncated band is allowed up to \(c_*/\alpha\).

## LCB3. Summable original-law microscopic physical work

Let \(S_\alpha\in[S_0,c_*/\alpha]\), for example
\(S_\alpha=p\log(1/\alpha)\). Sum LCB4 over the bands
\([2^jS_0,2^{j+1}S_0]\), with a truncated last band. The elementary
bound
\[
             \sum_{j\ge0}\sqrt{2^jS_0}\,F(2^jS_0)
                         \le C\sqrt{S_0}\,F(S_0)
\]
follows from geometric decay \(2^{-j/2}\) and the slowly growing
logarithmic factors. Hence
\[
 \boxed{\displaystyle
 \int_{e^{-S_\alpha}}^{e^{-S_0}}\int_0^T\omega(t)\int
       2|\nabla b_h\cdot(j_{1,h}-b_hj_h)|\,dy\,dt\,dh
 \le C_L{\log(e+S_0)\over
                    \sqrt{S_0}\log\log(e^e+S_0)}.}
 \tag{LCB5}
\]
This bound is uniform in the allowed sharp family and its finite
lower floor. Taking \(\limsup_{\alpha\downarrow0}\), then
\(S_0\to\infty\), gives a vanishing microscopic absolute physical
work tail in this LINEAR-WIDTH copy parameter.

No uniform assertion below \(e^{-c_*/\alpha}\) is made at fixed
\(\alpha\). BAT's saturated error would not support an arbitrary
infinite logarithmic interval at that fixed profile.

For the coherent stopped BCM mixture at the SAME bounded-velocity
stop, NPA's predictor argument gives
\[
                 f_{\alpha,\eta}(S)
                       \le f_{\alpha,H}(S)+\eta T.
\]
Its own spatial risk remains monotone. The same band calculation
therefore adds at most
\[
                            C_L\eta T\sqrt{S_\alpha}
 \tag{LCB6}
\]
to LCB5. This is an explicit age/floor price, not an unidentified
change of posterior or source. It vanishes on any diagonal with
\(\eta\sqrt{S_\alpha}\to0\).

## LCB4. Exact remaining relation to the kinetic-copy rectangle

The original kinetic spatial copy has width
\[
                    h=c_\sigma A^{1/\sigma}
                                      z^{1+1/\sigma}.
\]
Changing variables gives
\[
 dz=C_\sigma A^{-1/(1+\sigma)}
                         h^{-1/(1+\sigma)}\,dh.
 \tag{LCB7}
\]
LCB5 controls the integral of the physical-current density against
\(dh\). The original EWR rectangle instead requires the same
density against \(dz\), hence the additional
\(h^{-1/(1+\sigma)}\) weight in LCB7. On logarithmic bands this
weight grows exponentially in \(S\). The logarithmic estimate
LCB5 does not pay it.

Alternatively one can define a directed information balance using
the linear-width parameter \(h\). Its actual copy derivative is
the one for stable time proportional to \(h^\sigma\), and its
copy heat is still nonnegative:
\[
          \mathcal W_{\rm directed,linear}
                  =\mathcal W_{\rm phys,linear}
                               -\partial_h E,\qquad
                         -\partial_hE\ge0.
\]
It is a different directed observation family. Identifying it with
the old fixed-intensity kinetic-copy EWR current would require the
actual parameter-change terms; they cannot be removed by renaming
\(h\). All original physical sources, genuine deaths and their
perspective atom segments also remain.

Thus LCB supplies an actual critical physical band estimate, with
a genuine spatial decrement, in a specified alternate observation.
It does not prove the original EWR upper sign, remove copy heat,
or resolve the unrestricted problem.

Exact sources:
BAT `alternative_bounded_alive_spatial_trace_near_log_endpoint.md`,
`05940f0e05aa4980508ae862a37c20d92e6c699e`;
HMI `pairing_heat_aware_information_multiplier.md`,
`6287d13e4f54930c171fdb519805f111a9e217bc`, with weight companion
`96fae359c688b435f451bd8a32c64140b7a6e835`;
NPA `pairing_natural_copy_floor_absolute_work.md`,
`0e95e985f98ccb0a85dc43c7c7c321eccefbf545`;
common source-atom convention
`pairing_information_source_atom_convention.md`,
`e01b22aa6a93cb310bb0bf186ae09594608ca14b`;
HCT `../2026-11-02-evening/root_local_spatial_trace_higher_clock_cap.md`,
`3ef54b65fbe7918bba6f1510718d269112249297`.
