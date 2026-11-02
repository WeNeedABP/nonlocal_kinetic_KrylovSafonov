# A marked source bridge for the full observation current

Date: 2 November 2026. Author: `/root/covariance_tests`.
The weighted-compensator exponential argument and the improvement from a
logarithmic power 3/2 to a single logarithm were supplied by `/root` and
independently reconstructed here.
Status: complete auxiliary candidate; independent audit requested.
The exact Holder target and the normalized communication step remain open.

Dependencies: EPM/BQC/SHC; SCB, `root_source_color_relative_entropy.md`,
frozen `45df5aa45263d6f6c63e2f74227f57743686f59c`; FSC frozen
`7df7ac4fa129f15304f942725d401f7f0c3dc31b`; and ORB for the original
full-row observation convention. The marked extension needed below is
proved explicitly: a coarsened finite-category budget alone would not
justify conditioning on the actual mark w.

## MSC1. One reverse MARKED compensator and its two source colors

Use one actual EPM law on [0,T], its initially measurable binary label I,
the original even row k(t,z,w) in [lambda,Lambda], and the same reverse
future filtration throughout. The physical jump mark is w=Delta V. Honest
exclusive auxiliary category marks may be retained, but no physical event
is charged twice. Let J(dr,dw) be the reversed physical marked jump measure
and Pi(dr,dw) its predictable reverse compensator. They are locally finite
on finite annuli; use one compatible marked compensator on their increasing
exhaustion. The forward row is unchanged.

Here is a construction of that marked object. On a finite annulus A,
compensate the simple total count J_A to obtain its predictable increasing
compensator P_A. The finite expected event measure on the predictable
(omega,r) sigma-field times the standard Borel mark space A has marginal
E dP_A. Disintegrate it into a predictable probability mark kernel
pi_A(omega,r,dw), and set Pi_A=pi_A dP_A. Testing rectangles and then
monotone classes verifies the marked compensation identity for every
nonnegative predictable mark integrand. Uniqueness of predictable
compensators on a countable generating mark algebra makes these measures
consistent on nested annuli, outside one null set. Increasing exhaustion
therefore gives the single locally finite marked measure Pi used here.
This construction does not deduce markwise information from coarsened
source-color estimates.

Write Y for BQC's bounded reverse martingale, including its actual terminal
posterior extension, and let B_t be its canonical physical-right version.
Thus

    L=E B_0^2-E B_T^2=E[Y]_total,
    L_Sh=E h2(B_T)-E h2(B_0).

At a reverse physical jump r, the physical POSTphase is z=Z_(T-r),
the reverse prevalue is x=Y_(r-), and the reverse postvalue is y=Y_r.
For a finite annulus A form the finite measure

    Gamma_A=E int_(w in A)
       delta_(T-r,Z_(T-r),w,Y_(r-),Y_r) J(dr,dw).       (MSC1.1)

Its (t,z,w) marginal is beta_A. The source event color and the canonical
compensator color are the RN ratios

    beta_N^1=E int I delta_(T-r,Z_(T-r),w) J(dr,dw)=b_N beta,
    beta_C^1=E int I delta_(T-r,Z_(T-r),w) Pi(dr,dw)=b_C beta. (MSC1.2)

These use the same uncolored beta. Physical postphase and Y_(r-) are
reverse predictable, so compensation applies to every bounded predictable
mark test F(T-r,Z_(T-r),w,Y_(r-)). Optional projection of I at an actual
event uses Y_r; predictable projection against Pi uses Y_(r-), including
at predictable compensator atoms. Consequently

    b_N(t,z,w)=E_Gamma[y | t,z,w],
    b_C(t,z,w)=E_Gamma[x | t,z,w].                     (MSC1.3)

Conditional Jensen and the log-sum inequality now give the MARK-RETAINING
budgets

    int |b_N-b_C|^2 d beta <= E sum_physical_jumps |Delta Y|^2 <=L,
    int KL(b_N||b_C)d beta <= E sum_physical_jumps KL(Y||Y_-)<=L_Sh.
                                                              (MSC1.4)

First apply this on a finite annulus and a buffered time interval, then
increase both sets. Every event occurs once. Continuous reverse information,
nonphysical information jumps and possible reverse endpoint jumps are unused
nonnegative budget. Physical jumps have no deterministic endpoint atoms under
the original dt compensator. This proves the full-mark inequalities without
a radial-count factor.

This section needs only the marked expectation measures and Pi. If a marked
FORWARD birth kernel is later required, reflecting the compensators on a
countable generating mark algebra and disintegrating their actual marked
clock must be justified. No such born-path extension is presumed here.

## MSC2. The exact noisy-source decomposition of the BCI current

Use one fixed positive product Student convolution g with position and
velocity widths r_x,r_v, in free coordinates

    Theta_t(x,v)=(x-tv,v),       ell_t(w)=(-tw,w).

Let O=Theta_t Z_t+G, with G of density g, and define

    p(t,o)=density(O),       b(t,o)=E[I|O=o],
    a(t,o,w)=E[k(t,Z_t,w)|O=o],
    c(t,o,w)=Cov(I,k(t,Z_t,w)|O=o).

Convolve the POSTphase source beta and its two colored measures by this
same observation. Write their common density and colored RN ratios as

    beta_h(dt,do,dw)=p(t,o-ell)a(t,o-ell,w) dt do nu(dw),
    u_N=d S_g beta_N^1/d beta_h,
    u_C=d S_g beta_C^1/d beta_h.                       (MSC2.1)

Forward compensation and the state-only selected row identify

    u_N=b(t,o-ell)+c(t,o-ell,w)/a(t,o-ell,w).          (MSC2.2)

The positivity a>=lambda removes any ambiguity. The value u_C is instead
the canonical source color, defined by its own measure. It is not assigned
to an ordinary receiver posterior that may be undefined on that source.
Conditional Jensen under the common observation preserves (MSC1.4):

    int |u_N-u_C|^2 d beta_h<=L,
    int KL(u_N||u_C)d beta_h<=L_Sh.                  (MSC2.3)

Put b_pre=b(t,o-ell), b_post=b(t,o), and delta=b_post-b_pre.
On every finite annulus the time-integrated BCI current is exactly

    T_A=int_A beta_h [2(u_N-b_pre)delta-delta^2]
       =R_A+E_A,                                    (MSC2.4)

where

    R_A=int_A beta_h [(u_C-b_pre)^2-(u_C-b_post)^2],
    E_A=2 int_A beta_h (u_N-u_C)delta.               (MSC2.5)

The equality is just expansion of the two squares. It retains the actual
mixed prior, original coefficient, actual physical mark and the same noisy
readout. The new error is a source-color error; the remaining R_A is the
canonical receiving-source readout current. Neither square in R_A is
assigned a favorable sign.

## MSC3. Its source norm is finite on the WHOLE original stable row

The bounded Student scores imply

    |delta|<=min(1,C A_t |w|),       A_t=r_v^(-1)+t r_x^(-1).

For example, differentiate b=q/p: its derivative is the posterior covariance
of I with the corresponding logarithmic noise score, whose absolute value
is at most C divided by that observation width. This proves the bound
without a latent density, coefficient derivative or radial approximation.
Since int beta_h(t,do,dw)<=Lambda dt nu(dw),

    int_all_marks delta^2 d beta_h
       <=B:=C_(d,sigma,g) Lambda int_0^T A_t^sigma dt <infinity. (MSC3.1)

Here the standard split at |w|=1/A_t integrates min(1,A_t^2|w|^2)
against |w|^(-d-sigma)dw. All original small marks remain.
Therefore

    |E_A|<=2 sqrt(L B),                              (MSC3.2)

and the error integrand in MSC2.5 is absolutely integrable on all marks.
This already permits removal of receiving cutoffs with no intensity or
radial-count loss. The observation-dependent B has the expected critical
scale; no uniform bound as r_x,r_v decrease to zero is asserted.

## MSC4. A weighted compensator exponential lemma, including atoms

The following elementary fact supplies a sharper pure-label estimate.
Let A be an adapted purely discontinuous increasing process with jumps in
[0,1], finite mean terminal mass, and predictable compensator D. Then for
a>0, b=1-exp(-a),

    exp(b D_t-a A_t) is a positive supermartingale.   (MSC4.1)

At a predictable jump opportunity m=Delta D=E[Delta A|F_-]<=1. Convexity
on [0,1] gives exp(-a y)<=1-b y, hence the conditional multiplier is

    exp(bm) E[exp(-a Delta A)|F_-]
       <=exp(bm)(1-bm)<=1.                           (MSC4.2)

For the continuous compensator part, the same inequality bounds the jump
exponential drift by -b dD, canceling its positive continuous term. First
localize, apply the jump formula, and then use positivity and Fatou. This
also proves the result with infinitely many summable weighted jumps.

Taking a=log 2 and Cauchy--Schwarz yields

    E exp(D_T/4)<=sqrt(E 2^(A_T)).                   (MSC4.3)

Thus a forward exponential bound on the actual weighted event sum supplies
an exponential bound on its possibly atomic REVERSE compensator. No ordinary
reverse intensity or forward predictability of D is needed.

## MSC5. An actual reverse martingale pays the full-row trace error

Average the observation noise out of delta before forming the score. At
physical postphase z and mark w define

    f(t,z,w)=int g(G)
       [b(t,Theta_t z+G)-b(t,Theta_t(z-(0,w))+G)]dG.  (MSC5.1)

It is reverse predictable as a mark integrand: the postphase is available
before reverse observation of that physical jump. Its equivalent forward
value at prephase z-(0,w) is predictable for the original jump measure.
It has |f|<=1 and f^2<=q_t(w):=min(1,C A_t^2|w|^2), with constants enlarged
once. Use the ONE reverse marked compensator to define

    S_A=int_(w in A) f(T-r,Z_(T-r),w)(J-Pi)(dr,dw),
    A_A=int_(w in A) f^2 J,
    D_A=int_(w in A) f^2 Pi.                         (MSC5.2)

S_A is a true square-integrable reverse martingale. At a predictable atom
its increment is f(actual mark)1_event-int f(w)Pi({r},dw), so its jump
cap is TWO, not one. Its predictable bracket is

    <S_A>=D_A-sum_r [int_A f(w)Pi({r},dw)]^2 <=D_A.  (MSC5.3)

The forward upper row and f^2<=q give the structural exponential bound

    E 2^(A_A)<=exp(B),       E exp(D_A/4)<=exp(B/2),  (MSC5.4)

where B is enlarged only by the structural Student constants in MSC3.1.
For the first inequality, at a weighted forward jump y=f^2<=1,
2^y-1<=y; the predictable cumulant is bounded by int Lambda q nu dt.
The second is MSC4.3. These bounds are uniform over all finite annuli.

The bounded-jump martingale exponential estimate, including predictable
atoms, gives

    E exp(theta S_A-c(theta)D_A)<=1,
    c(theta)=theta^2/[2(1-2|theta|/3)],       |theta|<3/2.

It follows directly from the quadratic upper bound on exp(theta x) for
|x|<=2 and the conditional zero mean of each martingale increment. For
0<u<=1/4, Holder and interpolation of MSC5.4 give

    E exp(u S_A)
       <=[E exp(c(2u)D_A)]^(1/2)
       <=exp(B c(2u))<=exp(3B u^2),
    E exp(u |S_A|)<=2 exp(3B u^2).                  (MSC5.5)

Here c(2u)<=3u^2<=1/4, which is exactly the range paid by MSC5.4.

Optional and predictable projection of I, as in MSC1, identify the exact
pairing

    E_A/2=E[(B_0-B_T) S_A].                         (MSC5.6)

The initial reverse score is zero. B_T is in the initial reverse field;
the actual terminal-germ jump of Y at reverse zero is retained but the
physical source has no endpoint event. Thus no endpoint entropy atom is
silently inserted into this score or dropped from L.

For pure initial phase labels B_0=I, put chi=|I-B_T|<=1 and d=E chi=2L.
The density chi/d has entropy at most log(1/d). From MSC5.5,

    E[chi |S_A|]<= (d/u)[log(2/d)+3B u^2].

Choose u of order min(1/4,sqrt(log(2/d)/B)). It follows that

    |E_A|<=C L [sqrt(B log(e/L))+log(e/L)],           (MSC5.7)

with the value zero at L=0. This is a full original-row rare-error estimate
for the canonical physical trace conversion. It depends on the observation
scale through B, but not on receiving intensity, coefficient derivatives,
or the number of radial fields.

The scores converge in L2 on increasing symmetric annuli exhausting all
nonzero marks: the bracket of a difference is bounded by the corresponding
tail of int q_t(w)k nu dt, which tends to zero. Fatou preserves MSC5.5 in
the limit, and MSC5.6--7 therefore hold for the full-row score and error.

## MSC6. The remaining current and its exact limitation

The original full BCI current is well defined by the centered even-row
convention in ORB. Indeed its bounded noisy readout has a centered second
difference O(min(1,A_t^2|w|^2)). Along symmetric annular exhaustion, T_A
therefore converges, while MSC3 gives absolute convergence of E_A. Hence

    T_full=R_full+E_full,                            (MSC6.1)

with E_full paid by MSC3.2 or, for pure labels, MSC5.7. The remaining R_full
is the resulting symmetric improper limit of MSC2.5. Its two square terms
must NOT be separately integrated over infinitely many small marks; neither
has been shown integrable by itself.

This is a genuine paid bridge from the frozen coefficient-color current to
canonical physical receiving-source colors. It is still not a bound on the
entire current. The source color u_C and the ordinary noisy readout b_post
use different sampling measures. Their difference, together with the true
time/observation and kinetic transport faces in OVR/FPR, remains explicit.

FFC is a sharp scope test. In its full-floor short-horizon example,
L(T)<=C T^(1+sigma), 1<sigma<2, while one fixed-annulus frozen current is
c T^2+o(T^2). To match its originally fixed-phase observation to the free
coordinates used above, differentiate its convolved law at zero. The free
coordinate transport cancels, giving beta'_0=c_0(x)A_0(v), in FFC's
notation. Since ell_t=(-tw,w), the shifted posterior increment has

    d/dt Delta_(ell_t)beta_t|_(t=0)
       =c_0(x)[A_0(v+w)-A_0(v)]-w b'_0(x).

The extra term is odd in w and integrates to zero on the fixed symmetric
annulus. The same strictly positive current derivative and T^2 asymptotic
therefore hold for this free-coordinate observation. Here B=O(T) at a fixed
observation, so MSC5.7 makes E_A=o(T^2).
Consequently the canonical receiving-source current R_A itself has the
same positive leading term. Even this stronger physical trace payment
does not remove the surviving observation/transport mechanism.

For the normalized sharp two-anchor family, L tends to zero at fixed
positive observation width, so the paid error vanishes in the legal FMC
cutoff order. The next required step is an estimate of R_full combined
with its true variance/transport faces using that family's geometry and
the original continuous profile. No such estimate is asserted here.
