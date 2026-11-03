# Multiscale genuine sources force a noisy-position decoder floor

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete new auxiliary candidate; independent audit requested.

Actual broad jumps in very short recent windows force a quantitative
failure of every Borel velocity decoder from independently blurred
position. Varying the source radius gives a new low-order floor and
a logarithmic gain at order one. The proof retains the actual source
POSTfuture and removes repeated births by a factorial-count identity.
It neither conditions away future jumps nor transfers a Borel label
from path closeness.

The selected-output version has mass exponent TWO. It also gives a
moment-free inverse-power bound for ordinary posterior clipped-loss
dispersion. A buffered velocity-cap version is stated separately;
arbitrary future selection is not silently admitted.

## MSD1. Original law, observation, and exact conclusions

Let X'=V on a deterministic available interval [0,T], in dimension
d>=1. V is cadlag and purely discontinuous, with no continuous
velocity martingale, zero symmetric-truncation drift, and predictable
increment-even row K satisfying

    lambda |w|^(-d-sigma) <= K_t(w) <= Lambda |w|^(-d-sigma),
    0<sigma<2.                                           (MSD1)

The row can depend on the entire actual incoming history. No initial
velocity moment is needed for the uncapped assertions below. The
lower bound is used only on |w|<=1.

Let G be independent of the ENTIRE original path and of auxiliary
source markings. It has probability density g in W^(2,1)(R^d).
At terminal time t observe

    Q=X_t+ell G,       0<ell<=ell_0.                     (MSD2)

Constants may depend on d,sigma,lambda,Lambda and the W^(2,1) norms
of g, but not on the original law, its initial phase/history, or a
decoder. A standard Gaussian or the exact stable spatial marginal
of the repository's kinetic copy satisfies this hypothesis.

Assume t>=ell^(sigma/(1+sigma)); reducing this requirement by a
fixed structural factor would also suffice. Let E be a Borel set
of outputs and put m=P(Q in E). Let e:R^d->S^(d-1) and b:R^d->R
be arbitrary Borel functions. There are structural constants
c_1,c_2>0 such that, whenever

    ell^(1/(1+sigma)) <= r <= 1,

one has the ACTUAL original-law tail bound

 P(Q in E, |e(Q) dot V_t-b(Q)|>c_1 r)
                 >= c_2 ell m^2 r^(-1-sigma).           (MSD3)

Consequently, writing L(z)=min(1,z^2),

 E[1_(Q in E) L(e(Q) dot V_t-b(Q))]
                 >= c m^2 Psi_sigma(ell),               (MSD4)

where, for sufficiently small structural ell_0,

    Psi_sigma(ell) = ell,                  0<sigma<1,
                    ell log(1/ell),       sigma=1,
                    ell^(2/(1+sigma)),    1<sigma<2.     (MSD5)

The same lower bound applies to a vector decoder and its Euclidean
error, by choosing any one scalar component direction. The direction
in MSD3--4 may depend on the output itself.

The entire statement also holds conditionally on a genuine incoming
history, provided the stated future time is available. The independent
noise is not revealed separately to the estimator. The ordinary
unconditional version already permits an arbitrary initial law.

## MSD2. Fixed-radius genuine marking and two exact upper bounds

For each fixed 0<r<=1, mark a genuine even source with compensator

    nu_r ds Gamma_r(dw),
    Gamma_r(dw)=1_(|w|<=r)dw/(|B_1|r^d),
    nu_r=(lambda |B_1|/4)r^(-sigma).                    (MSD6)

This is dominated by one quarter of the original lower row on its
support. Fresh thinning leaves the physical path law unchanged.
The source's TOTAL intensity is the deterministic constant nu_r.
All original jumps, including subsequent marked source jumps, remain
in the actual future. No change of physical dynamics is made.

We use two original-row estimates. The conditional maximal bound is

 P(sup_(0<=u<=h)|V_(S+u)-V_S|>a | F_S)
                      <= C h a^(-sigma)                 (MSD7)

at genuine stopping times S with their true POSThistory. The right
side can of course be replaced by its minimum with one. It follows
from the original even stable upper row by the inherited stopped
martingale/maximal argument.

The exact focal convolution bound, proved in CST2, is

 ||Law(X_t | actual history at s)*g_ell
             -g_ell(.-X_s-(t-s)V_s)||_1
                      <= C (t-s)^(1+sigma)ell^(-sigma). (MSD8)

For clarity, Y_a^t=X_a+(t-a)V_a has dY_a^t=(t-a)dV_a. Evenness gives

 ||L_a^Y g_ell||_1
 <=(Lambda/2)int min(4,C_g(t-a)^2|w|^2/ell^2)
                                      |w|^(-d-sigma)dw
 <=C(t-a)^sigma ell^(-sigma).

Integrating bounded-test Dynkin proves MSD8. No initial velocity
moment is used, and arbitrary history dependence of the true future
is allowed. The bound holds at actual source POSThistories. Also,

    ||g_ell(.-z)-g_ell||_1 <= ||grad g||_1 |z|/ell.    (MSD9)

## MSD3. One true source: compare only the observed position and its mark

Fix a source time s<t, set u=t-s, and disintegrate its genuine event
measure by PREhistory and mark W. Its true POSTvelocity is
V_pre+W. Conditional on that PREhistory, W has law Gamma_r.
Let

    Q_free=X_s+u V_pre+ell G.

In this comparison experiment Q_free and W are independent after the
PREhistory is fixed. The decoder itself is unchanged.

For the actual source POSTfuture, MSD8 and then MSD9 show that the
joint law of (Q,W) is within the following total-variation NORM of
(Q_free,W):

    C[u^(1+sigma)ell^(-sigma)+u r/ell].              (MSD10)

Indeed first compare the conditional future for EACH admitted mark
with its own ballistic center X_s+u(V_pre+W); then remove uW using
MSD9 and integrate Gamma_r. This is a bounded-observation comparison,
not a comparison of strong solutions as a reset mark varies.

The uniform ball has the uniform projection estimate

 sup_(|e|=1,a in R) Gamma_r{|e dot W-a|<=2c_1 r}
                                                   <=1/4,  (MSD11)

after choosing structural c_1>0 sufficiently small. Therefore, even
with output-dependent e and b, the independent baseline satisfies

 P(Q_free in E,
   |e(Q_free) dot(V_pre+W)-b(Q_free)|>2c_1 r
                                      | PREhistory)
                         >=(3/4)P(Q_free in E|PREhistory).

This uses independence of W from the output in the BASELINE only.
No such independence is asserted for the actual endpoint.

The true POSTfuture maximal estimate gives

 P(|V_t-V_pre-W|>c_1 r | actual source POSThistory)
                                      <=C u r^(-sigma).    (MSD12)

Combining MSD10--12 and averaging PREhistories, the genuine source
cohort's mass on the event in MSD3 is at least

 (3/4)m_s-C[u r/ell+u^(1+sigma)ell^(-sigma)+u r^(-sigma)],

where m_s=P(X_s+uV_s+ell G in E) under the ORDINARY deterministic-time
history law. Predictable compensation makes this exactly the
PREhistory marginal of the source event measure. The ordinary future
version of MSD8 gives

                  |m_s-m|<=C u^(1+sigma)ell^(-sigma).    (MSD13)

These conditional-future inequalities can equivalently be applied
at each actual source stopping time and then disintegrated. A future
terminal event is never substituted directly into a predictable
compensator.

## MSD4. Selected-output window and repeated-source subtraction

Assume m>0. Choose a structural epsilon>0 sufficiently small and set

    h=epsilon ell m/r,       J=(t-h,t].                 (MSD14)

The required time is available because r>=ell^(1/(1+sigma)) and
h<=epsilon ell^(sigma/(1+sigma)). For u<=h,

 u r/ell                         <=epsilon m,
 u r^(-sigma)                    <=epsilon m,
 u^(1+sigma)ell^(-sigma)          <=epsilon^(1+sigma)m.
                                                               (MSD15)

The second and third estimates use ell/r^(1+sigma)<=1 and m<=1.
Choose epsilon using the constants in MSD10--13 and c_1, so that
the averaged conditional source miss in MSD3 is at least m/2.
If A denotes that terminal miss event, summing genuine sources gives

                   E[N_J 1_A]>=nu_r h m/2.             (MSD16)

The count N_J has deterministic compensator nu_r ds on J. Since it
is simple,

 E[N_J(N_J-1)]
   =2nu_r int_J E[N_((t-h,s))]ds=(nu_r h)^2.           (MSD17)

Only this factorial identity is required; no independence from the
terminal event, mark, or original future is assumed. Since

 N_J 1_A <=1_A+N_J 1_(N_J>=2),

one obtains

 P(A)>=nu_r h m/2-(nu_r h)^2.                         (MSD18)

Now nu_r h/m=(lambda |B_1|/4)epsilon ell/r^(1+sigma)
is at most a structural constant times epsilon. Shrink epsilon once
more to absorb the second term. Substituting MSD6 and MSD14 proves
MSD3.

This step is why the source selection remains genuine. We did not
condition the physical future on no later source, did not replace it
by free transport, and did not divide by a random source count. The
multiple-event correction is paid in its original probability law.

Each radius r may use its own auxiliary marking. These markings are
not required to coexist as disjoint channels. Every resulting bound
is about the SAME unchanged original endpoint law; hence the bounds
can be integrated in r.

## MSD5. Layer cake and the order-one logarithm

Integrate MSD3 in the loss layer cake over c_1 r with
ell^(1/(1+sigma))<=r<=1. It yields

 E[1_E L(e(Q) dot V_t-b(Q))]
   >=c ell m^2 int_(ell^(1/(1+sigma)))^1 r^(-sigma)dr. (MSD19)

The integral is bounded below by a structural constant if sigma<1,
equals (1/2)log(1/ell) if sigma=1, and is comparable to
ell^((1-sigma)/(1+sigma)) if sigma>1, for small ell. This proves
MSD4--5. In particular the logarithm comes from summing the actual
same-law lower bounds at all eligible source radii, not from adding
incompatible source intensities to the row.

DOC's natural-scale bounded-square floor is
ell^(2/(1+sigma)). MSD improves that power when sigma<1 and adds a
logarithm at sigma=1. At sigma>1 it recovers the same noise power by
a different source mechanism. Its selected-output mass exponent is
two, but its scope is an ORDINARY noisy-output set; DOC's separate
arbitrary copy-dependent population-weight conclusions are not
being replaced.

## MSD6. Moment-free ordinary posterior dispersion and inverse powers

The output Q has a density rho. Choose its ordinary conditional
velocity law pi_y, and define the Borel robust dispersion

 D(y)=inf_(|e|=1,a in R) int min(1,|e dot v-a|^2)pi_y(dv). (MSD20)

The infimum may be taken over countable dense direction/center sets:
the integrand is bounded and continuous in these parameters. This
also supplies Borel approximate minimizers. Apply MSD4 to them and
pass to the limit. For EVERY Borel E,

             int_E rho D >=c Psi_sigma(ell)(int_E rho)^2. (MSD21)

There is no velocity moment assumption in this formula. Taking
E={D<=z} gives

 int_(D<=z)rho <=min(1,C z/Psi_sigma(ell)).             (MSD22)

Thus D>0 almost everywhere for the output law, and for every 0<q<1,

           int rho D^(-q) <=C_q Psi_sigma(ell)^(-q).   (MSD23)

The endpoint q=1 is not asserted. This is an integrated estimate;
it is not a uniform pointwise covariance lower bound. When an
ordinary conditional covariance is finite, it dominates this
clipped-loss dispersion in every direction. No global covariance
existence is assumed for the full stable row.

## MSD7. Buffered actual velocity caps and finite covariance

There is a useful exact capped version that does not require an
initial moment. Fix R>=1 and let

 m_R(E)=P(Q in E, |V_t|<=R).

Then the same proof gives

 P(Q in E, |V_t|<=R+3,
               |e(Q) dot V_t-b(Q)|>c_1 r)
           >=c ell m_R(E)^2 r^(-1-sigma),             (MSD24)

and hence

 E[1_(Q in E)1_(|V_t|<=R+3)L(e(Q) dot V_t-b(Q))]
           >=c Psi_sigma(ell)m_R(E)^2.               (MSD25)

Here h=epsilon ell m_R(E)/r. To verify the only new point, set
H_s={|V_s|<=R+1}. The ordinary maximal bound and MSD8 give

 m_R(E) <=P(Q in E,H_s)+C u
         <=P(X_s+uV_s+ell G in E,H_s)
                           +C[u+u^(1+sigma)ell^(-sigma)].

Retain only source PREhistories in H_s. The mark uncertainty argument
still applies after this restriction. On the true POST good event
|V_t-V_pre-W|<=c_1 r, terminal velocity lies in B_(R+3). The extra
ordinary error u is at most epsilon m_R(E) since ell/r<=1. The same
source factorial subtraction closes. All constants are independent
of R, but the enlargement from R to R+3 is part of the theorem.

For a finite covariance consequence, write rho_R and rho_(R+3) for
the noisy output densities of the two actual velocity caps. Let
Sigma_(R+3)(y) be the covariance under the OUTER capped posterior and
zeta its least eigenvalue. Borel minimum-eigenvector and mean readouts
in MSD25 give

 int_E rho_(R+3) zeta
             >=c Psi_sigma(ell)(int_E rho_R)^2.       (MSD26)

Both densities refer to the same original path/copy law. On its
support put theta=rho_R/rho_(R+3) in [0,1]. Using E={zeta/theta<=z}
in MSD26 and layer cake yields, for 0<q<1,

 int rho_R theta^q zeta^(-q)
       <=C_q Psi_sigma(ell)^(-q) M_R^(1-q),
       M_R=int rho_R.                               (MSD27)

The theta factor is retained; no comparison between inner and outer
posterior densities is invented. Sets where theta=0 have zero inner
mass. If the initial velocity is structurally bounded and T is fixed,
the original upper maximal bound supplies one structural R with
P(|V_t|<=R)>=1/2 for all t<=T. Then MSD25--26 give a fixed-cap GLOBAL
bounded-loss and integrated covariance floor c Psi_sigma(ell).

## MSD8. What this does and does not close

The theorem is valid for the target's arbitrary measurable even
full rows, all d and orders, and the unchanged actual futures. It
provides a quantitative regularity property of POSITIVE-NOISE
posterior velocity information. The proof needs no inverse chart,
receiver symmetry, row likelihood budget, or law density.

Every lower bound still vanishes as ell tends to zero. A decoder
of exact X_t need not have any known approximation rate when fed
X_t+ell G. Consequently an unblurred Borel wholegraph is not excluded.
No sign of the original EWR current, no actual same-clock phase
overlap, and no unrestricted Holder estimate follows merely from
MSD4 or MSD23. The buffered cap and ordinary-output-set restrictions
must be preserved when inserting these bounds into another argument.

Sources used and checked: CST2,
`alternative_centered_source_age_spatial_current_transfer.md`,
`884c5052649665bcac71244547ff76267aeabbb1`, for the actual focal
convolution bound and exact stable-copy derivative verification;
DOC, `pairing_direct_noisy_decoder_concentration.md`, for comparison
with the inherited natural-scale result and its unchanged original
conditional maximal estimate. The probability proof MSD2--7 above
is independent of DOC's projection concentration argument.
