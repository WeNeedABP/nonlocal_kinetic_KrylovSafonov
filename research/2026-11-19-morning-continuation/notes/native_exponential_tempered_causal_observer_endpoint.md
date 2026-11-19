# The exactly exponential causal-observer endpoint for sigma greater than one

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **ETO32**, version 1. Status: proved observer theorem;
independent audit requested. No native current closure is asserted.

## 1. Source audit and precise new endpoint

Read the COMPLETE STC32 source
`alternative_soft_tempered_causal_log_kernel.md`,
`b6bc8cd06a7b3428bcdbbf7f2278c0a88e8d29ce`, including its full
missing-packet promotion rather than only its statement. This reviewer
previously audited that source in
`native_audit_soft_tempered_causal_log_kernel.md`,
`6effb67ad4b72e054f5b62e0d5daab10b97b2d48`. Also read the complete
BCT32 current tradeoff source
`receiving_capacity_borrowing_complete_current_tradeoff.md`,
`05cbe7f86b3c8ac91f23be57d4ab0b609589c82d`.

A targeted recovered-tree search for tempering, exponential observers,
log-score and Osgood notes located STC's TKH/HTK predecessors and the
existing current/clock obstructions. No exact exponent-one causal
observer theorem was found in that scoped search. This is a newly
recorded endpoint of STC's proof, not an exhaustive novelty claim.

STC states 0<a0<min(1,sigma). Its PACKET proof also works at a0=1.
For the full physical logarithmic clock the necessary remaining
integrability condition is sigma>1. Consequently fix

    d>=1, 1<sigma<2, b>0, c>0, m>=0,
    nu(dw)=|w|^(-d-sigma)dw, D_u w=(u w,w),

and define the actual symmetric phase Levy measure

    M_h=b int_0^h (s/h)^m exp[-|w|/(c s^(1/sigma))]
                                  (D_(s-h))_*nu(dw)ds. (ETO1)

All marks are retained. It defines one genuine infinitely divisible
probability law with a positive smooth phase density K_h. We prove
the required endpoint inputs explicitly below. This result does not
assert that a generic physical kinetic law has a phase density.

## 2. Exact scaling and a legitimate dominated packet family

Put t_*=b c^(-sigma) and
S_h=c diag(h^(1+1/sigma)Id_x,h^(1/sigma)Id_v). The same actual
variable substitution s=h r, w=c h^(1/sigma)W gives

    K_h(z)=det(S_h)^(-1)p(S_h^(-1)z),
    M_*=t_* int_0^1 r^m exp[-|W|/r^(1/sigma)]
                                      (D_(r-1))_*nu(dW)dr. (ETO2)

Use the separated slope intervals I1=[-1/4,-1/8],
I2=[-3/4,-5/8], and r_j=2^(-j). On both intervals the true density
dominates t_*4^(-m) exp[-B0|w|]nu(dw)du with B0=4^(1/sigma).
Choose any fixed B>B0 and the positive even packet density

    q(w)=Z^(-1) exp[-B sqrt(1+|w|^2)].                   (ETO3)

Every positive-order derivative of sqrt(1+|w|^2) is bounded.
Exponential differentiation therefore gives |D^ell q|<=C_ell q.
The ordinary Lipschitz inequality for sqrt(1+|w|^2) gives exactly

    exp(-B|e|)<=q(w+e)/q(w)<=exp(B|e|).                 (ETO4)

The dyadic domination is

    sum_j r_j^(-d-sigma)q(w/r_j)
             <=C |w|^(-d-sigma) exp[-B0|w|].           (ETO5)

For |w|<=1, split y_j=2^j|w| at one and sum the small geometric
and large exponential portions. For |w|>=1 absorb the factor
y_j^(d+sigma) using the strict margin B-B0 and sum the remaining
dyadic exponential tail. This uses B>B0, not strict concavity of
the exponent. Hence a small fixed multiple of the two slope packet
families is dominated by the TRUE M_*. Its remaining Levy measure
is nonnegative and remains an independent factor throughout.

## 3. Missing packets, full density, score and logarithmic increment

For each slope bin and level j, the packet count is Poisson with
mean delta |I_l|2^(j sigma). Its centered infinite sum has finite
conditional total variance, since sum_j2^(-j(2-sigma))<infinity.
Thus STC's actual infinite packet construction, including the
independent remainder, applies without a finite-activity substitute.

Let J be the first level whose two bins both contain marks. On J=j,
distinguish one mark from each bin. The map

    (w1,w2)->(u1 w1+u2 w2,w1+w2)

has a uniformly bounded inverse. The two-mark phase density has
relative derivatives bounded by C_ell2^(j|ell|) and translation
ratio bounded below by exp(-C2^j|e|). These inequalities survive
convolution with every other independent component and slope average.

Promote an array with first good level j by inserting one mark into
each missing bin of level j-1. There are at most two inserted marks
and at most three preimage possibilities. The Poisson probability
ratio is at least c2^(j sigma) for all large j. With fixed positive
probability each inserted phase mark has size at most C2^(-j), so
ETO4 bounds the new conditional density below by a fixed multiple
of the old density at EVERY phase point. Therefore the complete
unnormalized first-good contributions obey

    F_j(z)<=C2^(-j sigma)F_(j-1)(z),                  (ETO6)

just as in STC11. No missing coarse components or Poisson atoms are
discarded. Iterating yields sum_j2^(jL)F_j<=C_L p for every fixed L.
The first-good probability bound exp[-c2^(j sigma)] and the absolute
two-packet derivative bounds justify uniformly convergent derivative
series. The J=0 component is positive everywhere. Consequently

    p>0, p smooth,       |D^ell p|<=C_ell p.            (ETO7)

In particular the full relative score is bounded. Integration along
a line gives the sharper form needed at this endpoint:

    |log p(z+e)-log p(z)|<=C_1|e|.                    (ETO8)

The relative first and second derivatives also bound the logarithmic
Hessian. Combining that Hessian with ETO8 gives

    |delta_e^2 log p(z)|<=C F_1(|e|),
    F_1(r)=r^2 for r<=1, F_1(r)=r for r>1.            (ETO9)

These are estimates for the FULL density. The proof never compares
unrelated upper and lower exponential tails. Positive convolutions
with finite priors inherit the relative derivatives and translation
ratio, as in STC. The constant C_1 is finite but is NOT asserted to
equal the coefficient one in ETO1's endpoint tempering.

## 4. Full physical logarithmic clock, exactly for sigma>1

At an original velocity mark D0w, ETO2 and ETO9 give

    |delta_(D0w)^2 log K_h(y-z)|
                 <=C F_1(|w|/[c h^(1/sigma)]).

For EVERY even physical row 0<=q(z,w)<=U, the complete paired
generator is absolutely convergent and satisfies

    |L_q^z log K_h(y-z)|
       <=(C U c^(-sigma)/h)
                         [1/(2-sigma)+1/(sigma-1)].    (ETO10)

The two radial integrals are precisely int_0^1 r^(1-sigma)dr
and int_1^infinity r^(-sigma)dr. This step requires sigma>1;
the present estimate supplies no finite full outer logarithmic clock
at sigma<=1. No large physical mark is truncated to obtain it.

## 5. True age, transport and exponential own-noise tail

In slope coordinates, write s=h+u and

    ell(h,u,w)=b(s/h)^m exp[-|w|/(c s^(1/sigma))].

Both partial_h ell at fixed u and partial_u ell are nonnegative,
and their exact difference is (m/h)ell. The left-boundary Levy
test norm is O(s^(m+(2-sigma)/sigma)); its differentiated bound is
integrable. Thus the complete STC21 identities hold with actual
positive generators A_h,C_h and vertical endpoint

    B_h=L_(b_h),       b_h(w)=b exp[-|w|/(c h^(1/sigma))],
    partial_h K_h=A_h K_h,
    [v.grad_x,K_h*]=(C_h-B_h)K_h*,
    C_h-A_h=(m/h)L_(M_h).                              (ETO11)

The exact decreasing-age diagonal therefore keeps its genuine
negative vertical endpoint and its nonnegative own-amplitude term.
Neither is replaced by a convenient frozen convolution generator.

The normalized law also has a genuine linear exponential moment:
for some eta_*>0,

    int exp(eta_*|z|)p(z)dz<infinity.                  (ETO12)

For bounded phase jumps use their Levy cumulant and finite second
moment to get every linear exponential moment; a finite coordinate
cover gives a norm exponential moment. Large jumps form a compound
Poisson law. Since |D_(r-1)w|<=sqrt(2)|w|, its exponential jump
moment is finite for sufficiently small eta_*. The ordinary triangle
inequality bounds the exponential norm of a sum by the product of
those moments, and the Poisson formula completes the proof. This is
the a0=1 version of STC23; no strict subadditivity is required.

Hence observation-noise cutoffs of size C_N log(1/alpha) pay any
fixed polynomial fine-face error under the same original native
fine-face hypotheses. Native labels, sources, removals and currents
must still be justified on their actual laws.

## 6. Exact consequence for the current tradeoff, and what is missing

BCT's small-mark paired calculation uses ETO7 and is unchanged.
Its far-mark calculation needs only a<sigma, which holds at a=1
here. Its middle-band estimate can use ETO8. Thus the SAME generic
capacity-borrowing inequality is available for this exponential
observer, including its full marks and true endpoint, but the proved
upper coefficient remains of the type

    C(eps)<=C[1+{eps log(1+1/eps)}^(-p)],
    p=C_1-1>0, after harmlessly enlarging C_1 above one. (ETO13)

ETO8 does NOT identify C_1 with one or remove the polynomial
prefactors in an endpoint-density comparison. Therefore ETO13 is
not a critical logarithmic tradeoff. The strict-soft BCT lower bound
of order (log(1/eps))^(1/a) with a<1 cannot itself exclude a
logarithmic upper at a=1, but removing that particular obstruction
does not prove such an upper.

The exact next analytic obligation is a sharper same-output current
or relative endpoint comparison yielding the needed critical cost,
WITH the physical-time and age weights retained. Neither an Osgood
closure nor the unrestricted Holder theorem follows from ETO10 alone.
