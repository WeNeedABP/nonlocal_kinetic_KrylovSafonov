# A positive-age actual posterior retains the inverse-density multiplier

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: complete local diagnostic in the actual full-row class.

This tests the proposed use of WPD's covariance floor to pay CIG's
multiplier. Even a covariance bounded below by a FIXED positive
constant, together with the exact opposite-color velocity clearance,
does not eliminate the factor \(1/p\). The example is at a fixed
positive physical age and uses the matched Cauchy copy.

It does not show a failure of a more refined scale-integrated bound:
both local currents below vanish, at different rates. It is not a
target counterexample or a macroscopic communication obstruction.

## PIG1. One fixed actual law and genuine bounded-velocity stops

Work at \(\sigma=1\) in scalar position and velocity. Fix the
constant symmetric Cauchy velocity row
\[
                  K(dw)=c\,|w|^{-2}\,dw,
\]
with a fixed admissible positive amplitude. Let \(L_t\) be that
actual additive velocity process. Choose \(a>0\) and a smooth
probability density \(q\) supported in \([-a/16,a/16]\).
The immutable color \(I\) is balanced. Independently choose \(Y_0\)
with density \(q\), and set
\[
 X_0=(2I-1)a+Y_0,\qquad V_0=4I,\qquad
 V_t=4I+L_t,\quad X_t=X_0+\int_0^tV_s\,ds.
 \tag{PIG1}
\]
All initial phases lie in one fixed compact.

Choose a fixed \(0<\delta<1/8\). Reveal independently at initial
time a threshold \(R_\delta\) uniform on \([\delta,2\delta]\), and
stop this actual path at
\[
                  \kappa=\inf\{t:|V_t-V_0|>R_\delta\}.
 \tag{PIG2}
\]
This is a genuine individual stop, independent of the observation
width. Its death phase is the true POSTphase. The source row and
future have not been replaced.

Choose one fixed \(T>0\) so small that
\[
 (4+2\delta)T\le a/16,\qquad
 P(\sup_{t\le T}|L_t|>\delta)\le1/4.
\]
The latter follows from the original upper-row maximal estimate;
for example it is paid by \(C T/\delta\le1/4\).
Then every alive color has mass at least \(3/8\), and on the
fixed positive-time buffer
\[
                       J=[T/3,2T/3]
\]
its supports satisfy
\[
 \begin{array}{c|c|c}
 &\text{physical position}&\text{alive velocity}\\ \hline
 I=0&[-a-a/8,-a+a/8]&[-2\delta,2\delta]\\
 I=1&[ a-a/8, a+a/8]&[4-2\delta,4+2\delta].
 \end{array} \tag{PIG3}
\]
The opposite-color velocity gap is at least \(4-4\delta>3\),
globally in position. Thus the SAME-posterior clearance required
by the fixed-velocity colored-CDF algebra is satisfied without a
small spatial observation restriction.

The random running-maximum argument RFC2 shows that the positive-time
death law is atomless. Its true death measure supplies a common
finite continuous MC clock. The ordinary spatial marginals are
atomless even before using PTC: the independent smooth \(Y_0\)
is translated by a random displacement, and the stop depends only
on the velocity path and independent threshold.

If one wants the original-profile fidelity premises as well, choose
a fixed smooth \(\chi\), zero below 1, one above 3, with Lipschitz
constant at most one, and set \(U(t,v)=P_{T-t}\chi(v)\).
It is the true bounded backward Cauchy martingale profile.
On the alive bands in PIG3, \(|U-I|\le C T\). Choose fixed
\(K>C\), take the profile scale \(\alpha=T\), and reduce the fixed
\(T\) so that \(\alpha\le1/(8K)\). Then an independent RFC
fidelity threshold in \([K\alpha,2K\alpha]\) is not reached
before PIG2. A sufficiently large RVC absolute-velocity threshold
also does not alter these alive bands. This optional addition does
not create a varying sharp family: \(T,\alpha,K\) are fixed.

## PIG2. The matched positive Cauchy copy in a fixed physical gap

For each \(0<\ell\le a/8\), use the independent Cauchy spatial copy
\[
                 k_\ell(z)=\frac{\ell}{\pi(\ell^2+z^2)} .
\]
This is the exact spatial marginal of a reflected kinetic
\(\sigma=1\) copy at its compatible positive horizon and fixed
amplitude. Only the spatial width varies.

Let \(p_{i,\ell},j_{i,\ell}\) be the actual alive observed color
density and physical-velocity flux, as in CIG1. Take the fixed
output gap
\[
                         E=[-a/4,a/4].
\]
For \(t\in J,y\in E\), every latent alive position has distance
from \(y\) between \(5a/8\) and \(11a/8\). Therefore, uniformly
over this FIXED time/output region,
\[
              c\ell\le p_{i,\ell}(t,y)\le C\ell,
                         \qquad i=0,1 .
 \tag{PIG4}
\]
The lower bound includes the uniformly positive alive color mass.

The exact score of the Cauchy kernel is
\[
 \partial_y\log k_\ell(y-X)
                  =-\frac{2(y-X)}{\ell^2+(y-X)^2}.
\]
Its sign is negative on the entire left population and positive
on the entire right population. The fixed distance bounds give
\[
       \partial_y p_{0,\ell}\le-c_a p_{0,\ell},
       \qquad
       \partial_y p_{1,\ell}\ge c_a p_{1,\ell},
       \qquad |\partial_y p_{i,\ell}|\le C_a p_{i,\ell}.
\]
Writing \(p=p_0+p_1\), \(b=p_1/p\), this proves
\[
                   c\le b_y\le C,\qquad
                   c\le b\le1-c
             \quad(t,y)\in J\times E.
 \tag{PIG5}
\]
No asymptotic expansion or conditional density of the physical
velocity was used.

The actual observed conditional color velocities stay in their
respective bands. If \(\bar v_i=j_i/p_i\), then
\[
              3\le\bar v_1-\bar v_0\le5 .
\]
Consequently the exact transport determinant satisfies
\[
 \mathfrak d_\ell=pj_1-jp_1
        =p_0p_1(\bar v_1-\bar v_0),\qquad
                c\ell^2\le\mathfrak d_\ell\le C\ell^2 .
 \tag{PIG6}
\]

## PIG3. Covariance is uniformly nondegenerate, yet the multiplier diverges

Keep WPD's fixed positive weight \(w(v)=(1+v^2)^{-1}\).
It is bounded above and below by positive constants on the two
alive velocity bands. Thus the weighted posterior color masses on
\(J\times E\) are both bounded below. The two weighted conditional
color means still lie in those separated bands. The elementary
between-color variance identity gives
\[
          \operatorname{Var}_{\pi_{w,t,y}}(V)\ge c_*>0
                 \quad\hbox{uniformly in }\ell .
 \tag{PIG7}
\]
This is stronger than WPD's \(\ell\log(1/\ell)\) floor.
The observed weighted density is nevertheless
\(\rho_w\asymp p\asymp\ell\). The same-posterior opposite-color
clearance is also uniformly positive.

CIG's physical information multiplier therefore obeys
\[
                         m_\ell=\frac{2b_y}{p}
                                  \asymp\ell^{-1}.
 \tag{PIG8}
\]
Neither inverse covariance nor the clearance constant carries
a compensating factor of \(\ell\).

This example uses a stopped population. The variance statement
PIG7 is proved directly from its actual posterior and is not
obtained by incorrectly applying an un-killed WPD theorem after
an arbitrary deletion.

## PIG4. Exact source-corrected work and the quantified loss

Let \(\Omega_{F,1,\ell}\) be the total-CDF/color-one RHF work in
its OWN copied MC chart, and let \(\mathcal S_\ell\) denote the
COMPLETE cumulative mass-source term from CIG5:
\[
 \mathcal S_\ell=\frac{G_\ell p_{1,\ell}}{J_\ell}
                                  d\widehat t\,d\widehat x .
\]
For singular continuous source time, this means the lawful common
observation limit and its continuous positive-copy trace. Define
the source-corrected work
\[
                    \Xi_\ell=\Omega_{F,1,\ell}-\mathcal S_\ell .
\]
Every true death remains in the full work and in
\(\mathcal S_\ell\); none has been deleted. The exact identity is
\[
 \Xi_\ell
    =\frac{\mathfrak d_\ell}{J_\ell}
                                  d\widehat t\,d\widehat x .
 \tag{PIG9}
\]
In particular its physical push has the positive density
\(\mathfrak d_\ell\,dt\,dy\).

Choose a fixed nonnegative smooth physical cutoff \(\zeta(t,y)\)
supported in \(J\times E\) and positive on a smaller rectangle.
The actual chart maps of this retained compact lie in a common
bounded region: the clock, phase masses and physical output
coordinate are uniformly bounded. By PIG6 and change of variables,
\[
             \|(\zeta\circ G_{\rm chart,\ell})\Xi_\ell\|
                                      \asymp\ell^2 .
 \tag{PIG10}
\]
But its exact physical information pairing is
\[
 \begin{split}
 \left\langle\Xi_\ell,
        (\zeta m_\ell)\circ G_{\rm chart,\ell}\right\rangle
   &=\int\zeta\,2b_y(j_1-bj)\,dt\,dy\\
   &\asymp\ell .
 \end{split} \tag{PIG11}
\]
Thus the ratio of the information pairing to the source-corrected
work variation diverges like \(1/\ell\), despite FIXED positive
physical age, bounded alive velocities, fixed clearance, uniformly
nondegenerate weighted covariance and a genuine atomless source
clock.

The variation of the separate source term need not scale as
\(\ell^2\). This is why PIG9 explicitly subtracts it in the exact
gauge; no uncontrolled cancellation is being hidden in a claimed
small whole-source estimate.

## PIG5. Exact implication for the remaining research gate

The covariance floor controls a velocity inverse moment. It does
not provide a lower bound for the spatial output density in the
inverse-density multiplier \(2b_y/p\). WPD's positive-power
integrability of \(\rho_w\) is likewise consistent with PIG4:
this output gap has SMALL density. It cannot by itself estimate
that inverse-density factor against an arbitrary finite CDF work
measure.

The example does not rule out a bound using the ACTUAL determinant's
additional density factors, or a suitable scale integration with
its own weights. Indeed the physical pairing here is \(O(\ell)\),
so, for example, its integral against \(d\ell/\ell\) near zero is
finite. Both measures vanish; no order-one communication or
Hölder counterexample follows.

The full EWR current still includes the nonnegative copy-heat
term CIG8, with every actual source and rectangle face. Nothing
above assigns that term a favorable cancellation. A successful
bridge must retain the density-sensitive multiplier/source pairing
AND the full copy contribution. PIG proves that even the strongest
pointwise covariance floor cannot replace the first obligation by
a scale-uniform multiple of RVC work variation alone.

Exact predecessors:
CIG `pairing_colored_cdf_information_gauge_and_multiplier.md`,
`41e433c88a08cf0c184bf3f521703b0fc880d488`,
with required CIS companion
`pairing_information_calibration_current_and_compact_scope.md`,
`332df23aa044844b605e5bd3d0b8b9e1ff1ba6ea`;
RVC `pairing_randomized_fixed_velocity_binary_work.md`,
`0bdf8fe8a4b11ce565e1f8fc5d3025048f9b0b64`;
WPD `alternative_weighted_pointwise_decoder_all_dimensions.md`,
`c465ab198d25b3592c4e65e8d1080c038608efbc`.
The PIG calculation itself uses only the explicit Cauchy kernel,
the unchanged additive full row, and the stated genuine stops.
