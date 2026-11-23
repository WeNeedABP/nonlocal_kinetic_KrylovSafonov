# The excess Gaussian core has a risk-scale Osgood bound

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **HOC37**.
Status: proved core estimate and complete-current reduction with a
retained signed outer term; independent audit requested. The outer
receiving/source/optimizer/copy gate is not estimated here.

## 1. Exact antecedents and purpose

Read HCC37, `cdac4e0e23ff24d79836323b9d8d1a80bf60df68`, with audit
`652943deb2e74e2d1736b35bb0d978ae25e29c83`; HPS37,
`bac7fefd83b3fa8a13a56a05e444b2670198c4dc`; HPE37,
`988fa0496328671ae425faede1f9ee56f8c767c1`; ACD37,
`b5bca306e9c93890bfcfb041b2de0dd6b20ba282`, with audit
`9b67e847d16224451470bd4d8d4038308ffed0e1`; and KHG37,
`repair_knapsack_curvature_headroom_and_exact_raw_gain.md`, exact
`81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8`.

The inherited Gaussian entropy calculation is GOC35,
`40c216a644e0b22bea13f30bffb996f9fdba6411`, with matching audit
`ccf7d80e1ec1b5468e0ebabd0b19e6f96e0d2574`. The full RFC35/CFC35
covariance-association and inverse-clock arguments were read and
used in RGC37, `a2f0a7e6c755c3016a639dc9f61ec1aa20dafbeb`.
They apply below to the new positive hinge risk after its monotonicity
is checked explicitly.

HPS bounded the whole physical scalar completion by a first-power
amplitude clock. Its sharper quadratic core is sufficient for a
subcritical risk Osgood estimate. This note keeps that core separate
from the entire signed outer receiving term and, crucially, preserves
the constant physical JOINT Bregman floor instead of spending it twice.

## 2. Exact excess collision and its Gaussian core

Use the actual RTO Gaussian, current source z, output y and old hinge
decision of HCC. Let e=y-z,

    xi=kappa^(-1)L_t^T Gamma^(-1)e,
    p_i=(1-h_i(z)/L-s_i theta(y))_+.

For every physical mark w define the raw receiving hinges with the
SAME fixed output decision

    x_i,+ =1-h_i(z+L_t w)/L-s_i theta(y),
    x_i,- =1-h_i(z-L_t w)/L-s_i theta(y),
    r_+ =K(e-L_t w)/K(e), r_- =K(e+L_t w)/K(e).         (O1)

At an active sender p_i>0 the complete scalar in HPS is

    T_i=r_+(x_i,+)_+^2+r_-(x_i,-)_+^2
                                      +2p_i^2-2p_i(x_i,++x_i,-). (O2)

At p_i=0 use T_i=r_+(x_i,+)_+^2+r_-(x_i,-)_+^2>=0.
This is exactly the source-completed physical collision; all true
heights, kernel shifts and inactive-source births remain.

Let the actual row be q=a+r1_E, 0<=r<=Q. The Gaussian-fixed-height
form and the output-translated joint form of HCC give the same identity

    T_r=(1/2)sum_i int mu(dz)int K(e)dy int_E r(z,w)T_i nu(dw)
        =B_r+W_r.                                    (O3)

The constant floor instead has exact Euler cancellation and contributes
a B_1>=0. Hence the physical current is

    Physical_current(q)=S_q+a B_1+T_r.                 (O4)

There is no need to bound the constant floor by HPS's negative
majorant. It stays available as the complete joint Bregman reserve.

Choose a fixed small numerical c_0>0 and define the source/output
dependent symmetric mark core

    E_core(Gamma,z,y)={|kappa w|sqrt(1+|xi|^2)<=c_0}.   (O5)

Write T_r=T_r,core+T_r,out by partitioning the literal integral O3.
The outer term includes every remaining controlled receiving mark,
with its actual sign. Its dependence on the observer and output
does not change the row or its law; this is only an integral split.

For Gaussian ratios r_+=exp(-B+A), r_-=exp(-B-A), with
A=kappa w.xi and B=kappa^2|w|^2/2, HPS's complete-square estimate
gives on O5

    T_i>=-C p_i^2(A^2+B)
        >=-C p_i^2 kappa^2|w|^2(1+|xi|^2).            (O6)

The inactive-source inequality is immediate. Integrating the entire
core against r<=Q and the stable measure gives

    T_r,core>=-C Q kappa^sigma int mu(dz)int K(e)
                         sum_i p_i^2(1+|xi|^2)^(sigma/2)dy. (O7)

Indeed the radial cutoff is c_0/[kappa sqrt(1+|xi|^2)], and its
quadratic stable integral has the displayed exact homogeneity.
No outer tail has been treated as zero; it remains T_r,out.

## 3. A fixed-covariance risk-scale noise estimate

Set beta=sigma/2 in (0,1). At each source at most one hinge is
active, so phi=sum_i p_i^2 is bounded by four. Its true integral
under mu(dz)K(y-z)dy is F_Gamma. Under that reference probability,
the directional Gaussian score xi is a standard d-dimensional
normal, regardless of the source and covariance.

The elementary Gaussian entropy split therefore gives

    int mu K phi(1+|xi|^2)^beta
           <=C_(d,sigma) F_Gamma[log(C/F_Gamma)]^beta. (O8)

For example split |xi|^2 at R proportional to log(C/F_Gamma).
The low part is at most C F_Gamma(1+R)^beta. The high Gaussian
moment is at most C exp(-cR), since phi<=4, and the proportionality
constant in R makes it no larger than C F_Gamma. This uses the
literal nonnegative optimized loss, not a signed gauge or its
baseline. No density or moment assumption on mu is required.

Let omega(x)=x[log(C/x)]^beta, with C large enough and 0<=x<=1.
The value F_Gamma<=1 follows from the legal trial theta=0 and
g_0+g_1<=1. Thus omega is increasing and concave on the entire
range being used, and O7 becomes

    T_r,core>=-C Q kappa^sigma omega(F_Gamma).          (O9)

## 4. Actual covariance averaging preserves beta

At fixed current mu,h, the hinge risk is increasing in covariance
in the positive-semidefinite order. To see this, add a common
Gaussian output noise. At a new output, minimizing the mixture
of old conditional loss functions is no smaller than the mixture
of their separately minimized values. Integrating proves the
monotonicity for this exact hinge decision, not an inherited
posterior from another functional.

Adding a point to the actual future Poisson covariance field increases
Gamma. Consequently omega(F_Gamma) is increasing in that field,
whereas kappa^sigma=(L_t^T Gamma^(-1)L_t)^(sigma/2) is decreasing.
The independent-Poisson association used in RFC/RGC gives

    E[kappa^sigma omega(F_Gamma)]
       <=E[kappa^sigma] E[omega(F_Gamma)]
       <=(C/tau) omega(E F_Gamma), tau=T-t.             (O10)

One may first truncate the decreasing inverse clock, apply association
on finite observer restrictions, then use its CFC positive-age moment
and bounded loss to pass the limits. Concavity of omega gives the
last Jensen step. The actual prior and heights are independent of
realized N by the law construction. There is no averaging after a
raw selector or hidden conditional-pair law in O10.

The resulting complete core debit is

    E T_r,core>=-(C Q/tau) Fbar[log(C/Fbar)]^(sigma/2). (O11)

In particular no additional inverse-covariance logarithmic exponent
is introduced by a crude Holder estimate.

## 5. The complete actual-current inequality with the outer term retained

Let Copy_t F denote the WHOLE actual variance-addition value current.
It includes each changed-copy minimizing decision. HCC/ACD imply

    Fbar'(t)=E[S_q+a B_1+T_r-Copy_t F].                (O12)

Equivalently one may use HCC's old linear copy plus its positive
adaptation, or ACD's averaged old-decision dilation. They are
representations of the same term and cannot be summed.

Combining O11--O12 gives

    Fbar'(t)
      >=E[S_q+a B_1+T_r,out-Copy_t F]
         -(C Q/tau)Fbar[log(C/Fbar)]^(sigma/2).         (O13)

The source S_q, full joint floor a B_1, signed outer excess and
entire copy are all still present. Thus both HAC's source payment
and JBR's floor payment can be tested on their appropriate retained
resources. O13 does not count a floor that was already discarded
by an all-q HPS estimate.

On each fixed classical/annular/positive-age stage, the split is
legitimate and all original tails and source terms have their
declared finite-current meaning. A later exhaustion must retain
the whole signed outer term and the actual law. O13 is not a
statement that its outer integral vanishes or has a favorable sign.

## 6. The exact headroom gain can be added on the same actual prior

Use the fixed enlarged interval and relaxed curvature parameter of
KHG. Let q_* be its actual optimizer for THIS hinge objective, and
q_0=a+r_0 1_E the strict inner reference. It has

    kappa_h<=r_0<=Q-kappa_h,
    A_(q_0)h_i+delta J_i<=-2eta-kappa_h J_i.

At the actual mu_t let lambda>=0 minimize the raw scalar dual and
let G be KHG's gain. Complete-current comparison is exact before
any source replacement:

    Fbar'(t)=Complete_current(q_0)+int G mu_t,
    G>=kappa_h int_E|Abar-lambda d|dm
                              +lambda(eta+kappa_h J_i). (O14)

Apply the same core split to r_0, not to a law generated by q_0.
Because its source inequality is pointwise, this is a legitimate
instantaneous comparison on the unchanged actual prior. With
Q_ref=Q_0+kappa_h bounding r_0, O13 strengthens to

    Fbar'(t)
      >=E[S_(q_0)+a B_1+T_(r_0),out-Copy_t F]
           +int G mu_t
         -(C Q_ref/tau)Fbar[log(C/Fbar)]^(sigma/2).     (O15)

The observer, material heights and old decisions in every term of
O15 are the SAME ones from q_*'s actual marginal. Only the physical
row inside the instantaneous linear comparison is changed.
The strong q_0 source and the positive gain have not been spent.

KHG also gives the useful immediate consequence

    G>=kappa_h int_E|Abar|dm.                          (O16)

Indeed |Abar|<=|Abar-lambda d|+lambda|d| and J_i contains the
whole annular absolute curvature. Equivalently the row
q_ref+2kappa_h 1_(Abar>0)1_E is feasible under delta=delta_0-2kappa_h.
It directly gives a gain 2kappa_h int_E(Abar)_+dm over the original
reference. These are alternative uses of the same headroom; they
are not additional independent reserves to add to G.

## 7. A concrete remaining gate and its scope

Equations O13 and O15 isolate a specific obligation. The small
Gaussian marks already have a genuine subcritical Osgood debit
with exponent sigma/2<1. A complete proof must now compare the
OUTER receiving/source/copy combination, possibly using the exact
raw variation and dual-curvature gain in O14, to an admissible
relative error or uniformly paid remainder.

The first-power small-amplitude mechanism in HLG/HWC lies in this
outer mark region. It cannot be dismissed by a local decision-
gradient estimate. Conversely it is not a native obstruction:
the full true receiving heights, common spatial receiver geometry,
source curvature, joint Bregman floor and actual optimizer gain
have all deliberately been kept in O15 for that test.

No bound for the retained outer gate, no singular-face law limit,
and no unrestricted Holder conclusion is asserted by this reduction.
