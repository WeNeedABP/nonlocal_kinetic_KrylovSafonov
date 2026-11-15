# Affine physical-mark channels have bounded interval information

Date: 2026-11-15 UTC. Author: `/root/independent_route`.
Abbreviation: **AMI**, version 1.
Status: complete auxiliary proof; independent audit requested.

Provenance: `/root` proposed the physical-mark Renyi information test
after FIO/QFO. The interval-mixture argument and reference-to-mixture
conversion below were derived by `/root/independent_route`. In parallel,
`/root/lag_flux` is studying the different, genuine affine exponential
waiting prior. That result is not an input here.

## 1. Exact channel and theorem

Let the normalized isotropic stable measure on R^d satisfy

    integral [1-cos(eta.w)] nu_sigma(dw)=|eta|^sigma,
    0<sigma<2.

For eta!=0 define the probability measure

    P_eta(dw)=[1-cos(eta.w)] nu_sigma(dw)/|eta|^sigma. (AMI1)

Let t be uniform on an interval, and let eta(t)=z+tH be affine. By an
affine change of the time parameter it suffices to take t in [0,1].
Assume the path is not identically zero. Its possible single zero has
zero prior mass and is immaterial. Write P_t=P_eta(t) and

    Pbar = integral_0^1 P_t dt.

For 1<p<2, the actual-mixture Renyi moment obeys

    I_p := integral_0^1 integral (dP_t/dPbar)^p dPbar dt
       <= [64(3/2)^sigma]^(p-1)/(2-p).            (AMI2)

The bound is independent of d, H, z, the original interval length, and
every physical-mark partition. In particular its right side tends to
one as p decreases to one. The conditional mark Shannon information is
at most

    integral_0^1 D(P_t || Pbar)dt
                <= log[64(3/2)^sigma]+1.         (AMI3)

If H=0, the channel is constant and I_p=1. No cutoff in the physical
marks is made. A deterministic measurable partition of the marks, and
an additional independent symmetric sign, satisfy the same bounds.

## 2. A uniform endpoint inequality for an affine phase

For every real theta,beta,

    integral_0^1 [1-cos(theta+u beta)]du
                         >=(1/16)[1-cos theta].  (AMI4)

Here is an explicit verification, including all phase sizes. Put
a=beta/2 and m=sin(a)/a, with m=1 at a=0. The left side equals
1-m cos(theta+a). For a fixed c in (0,1), its lower bound by
c(1-cos theta) is equivalent to

    |m exp(i a)-c| <= 1-c,

which follows from

    [1-m^2]/[2(1-m cos a)] >= c                  (AMI5)

when a!=0. For 0<|a|<=1, Taylor bounds give

    0<=m<=1-a^2/7,
    1-m cos a=1-sin(2a)/(2a)<=2a^2/3.

Thus the ratio in AMI5 is at least 3/28. For |a|>=1, the monotonicity
of sin(a)/a on (0,pi), followed by |sin(a)/a|<=1/pi for |a|>=pi,
gives |m|<=6/7. The ratio is then at least
(1-36/49)/4=13/196>1/16. The a=0 case is immediate. This proves AMI4.

## 3. The actual mixture dominates each channel at its local age scale

Suppose H!=0 and eta(t)!=0. Set

    delta_t=(1/2)min(1,|eta(t)|/|H|).

There is a one-sided interval I_t of length delta_t starting at t and
contained in [0,1]: take the right interval for t<=1/2 and the left
interval otherwise. Throughout it,

    |eta(s)| <= |eta(t)|+delta_t|H| <=(3/2)|eta(t)|.

The direction reversal for a left interval merely changes beta's sign
in AMI4. Therefore, pointwise in the physical mark w,

    integral_0^1 [1-cos(eta(s).w)]/|eta(s)|^sigma ds
      >= delta_t [1-cos(eta(t).w)]
                              /[16(3/2)^sigma |eta(t)|^sigma].

At a possible zero of eta(s), the integrand may be assigned zero;
this does not affect the integral. Consequently

    dP_t/dPbar <= C_sigma max(1,|H|/|eta(t)|),
    C_sigma=32(3/2)^sigma.                       (AMI6)

This domination uses the ACTUAL uniform-interval mixture. It does not
replace that mixture by a conveniently chosen reference measure.

Let t_0=-(z.H)/|H|^2. Orthogonal projection gives
|eta(t)|>=|H||t-t_0|. For 0<q<1,

    integral_0^1 max(1,|t-t_0|^(-q))dt
                          <= 2^q/(1-q).         (AMI7)

For t_0 in [0,1], this follows by integrating on either side and using
concavity of s^(1-q). For t_0 outside that interval, shifting the pole
to the nearer endpoint only increases the integral, and gives the
smaller bound 1/(1-q). Combining AMI6--7 with the fact that every P_t
is a probability gives AMI2 for q=p-1.

The same calculation with the logarithm gives AMI3: the integral of
log max(1,|t-t_0|^(-1)) is at most 1+log2. Alternatively, use the
Renyi moment bound and let p decrease to one. The positive log part is
integrable by AMI6--7; the negative part has the usual probability
relative-entropy lower bound, so this passage is legitimate.

## 4. Partition invariance

For any finite or countable measurable physical-mark partition (B_j),
including its complement, put p_j(t)=P_t(B_j) and bar_p_j=Pbar(B_j).
Conditional Jensen under Pbar on each B_j gives

    sum_j p_j(t)^p/bar_p_j^(p-1)
              <= integral (dP_t/dPbar)^p dPbar.   (AMI8)

Zero terms are interpreted by continuity. Therefore arbitrary band
subdivision cannot increase the left side beyond AMI2. Giving each
band an independent sign with probability 1/2 leaves this sum exactly
unchanged. The statement controls mark information, not the raw number
of labels and not a sum of unweighted label Lp powers.

## 5. A general reference-to-mixture conversion

The following fact is independent of stable kernels. Let pi(dt) be any
probability prior, P_t probability channels absolutely continuous with
respect to a probability reference m, and L_t=dP_t/dm. Set
bar_L=integral L_t pi(dt), so the actual mixture is Pbar=bar_L m.
For 1<p<2,

    integral pi(dt) integral (dP_t/dPbar)^p dPbar
      <= [integral pi(dt) integral L_t^[1/(2-p)] dm]^(2-p). (AMI9)

Proof: put q=p-1 and use the joint probability law pi(dt)P_t(dw).
Holder's inequality with exponents 1/(1-q) and 1/q gives

    E_joint[(L_t/bar_L)^q]
      <= [E_joint L_t^[q/(1-q)]]^(1-q)
                                      [E_joint bar_L^(-1)]^q.

The second expectation is m{bar_L>0}<=1. The first is the reference
moment in AMI9. This proves the claim without a pointwise lower bound
on the mixture. In particular, a reference moment bounded by
exp(C(r-1)) for r>1 near one implies an actual-mixture moment bounded
by exp(C(p-1)) for p>1 sufficiently near one.

This conversion was sent to `/root/lag_flux` for possible use with the
true affine waiting prior. It does not prove that prior's reference
moment estimate by itself.

## 6. Why an arbitrary correlated age prior is a real extra obligation

Uniform interval sampling matters. Already in d=1, eta(t)=t on [0,1],
take a prior assigning equal masses 1/J to t_j=R^(-j), j=1,...,J,
with a fixed R>2. Let

    E_j={w:1/t_j<|w|<2/t_j}.

The sets E_j are disjoint and P_(t_j)(E_j)=a_sigma>0. The stable
scaling calculation gives, for s=t_k/t_j,

    P_(t_k)(E_j)
       <= C_sigma min(s^(2-sigma),s^(-sigma)).    (AMI10)

Summation over the geometric t_k shows Pbar(E_j)<=C_(sigma,R)/J.
Applying Jensen to the single event E_j for channel t_j yields

    I_p >= c_(sigma,R,p) J^(p-1).                (AMI11)

Likewise binary-event relative entropy gives average Shannon
information at least a_sigma log J-C_sigma,R. Thus no structural
information bound holds for all age priors. If desired the atoms can
be replaced by short disjoint intervals of fixed small relative width;
the same estimates hold with adjusted constants, while the prior is
absolutely continuous.

This is a channel counterexample, not a kinetic-law counterexample.
Native correlated prefix-age densities must be handled using their
actual structure. AMI does not supply a uniform bound for those
densities, a common-output spatial estimate, arbitrary-set absolute
continuity, or the target Holder theorem.

## 7. Continuation point

The affine mark observation carries only bounded Renyi information
when the age prior is uniform on one interval, even through a zero of
the affine frequency. This replaces a supremum over independently
chosen physical-band scales by an averaged, partition-invariant cost.
The next exact question is whether genuine affine waiting laws and
their subsequent conditioning preserve a useful information budget
through the full prefix recursion. The positive common prefix budgets
in FIO remain the established interface until that is proved.
