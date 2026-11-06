# Sharp likelihood moments for finitely many sequential tagged resets

Date: 2026-10-26. Author: /root/independent_route, from a calculation
communicated by /root and independently reconstructed here.
Status: complete auxiliary candidate, author checked; separate audit requested.
This is not a solution of the unrestricted Holder target.

## RLM1. Precise marked laws and stopping convention

Let P be an actual original jump law on a bounded time horizon [0,T],
with predictable velocity increment density K_t(w). It may be one component
of a joint kinetic comparison, and K may depend on the whole past.
Fix a common stopping rule tau<=T; stopping retains the exit jump and
any tag at that jump.

Adjoin uniform marks theta in [0,1] to the original jumps. Before the first
tag add a predictable nonnegative density j_t(w), with

    J_t=int j_t(w)dw<=J0<infinity,
    r_t(w)=j_t(w)/K_t(w) in [0,M],                       (RLM1.1)

and put j=0 after the first tag and after stopping. A jump is tagged when

    theta<=r_t(w)/(1+r_t(w)).

The flag is this same path functional under both laws. It is not an
independent event excluded from the reference law.

Define the stopped likelihood

    R_t=exp{int_(0,t wedge tau] int log(1+r_s(w)) N(ds,dw)
                        -int_0^(t wedge tau) J_s ds}.    (RLM1.2)

Its current-jump factors are 1+r; its continuous finite-variation
differential is -R J dt. Under Q=R_T P the full marked intensity is
(K+j)dw dt dtheta. Therefore tagged jumps have density j and untagged
jumps have density K. In particular the original jumps are all retained
under Q. After its first tag R is constant until the common endpoint.

For infinite activity, log(1+r)<=r and int rK=int j<=J0 make the logarithmic
jump sum integrable under P. The crude localized estimate

    E_P R_t^2<=exp(M J0 T)

follows from the drift R_-^2 int r^2K<=M J0 R_-^2.
It supplies uniform integrability, mean one, and the change of measure
before the sharper estimate below is used. One can first truncate jump
activity, localize R, and then pass by this bound. Under Q the weighted
logarithmic sum is likewise integrable because
int log(1+r)(K+j)<=(1+M)J0.
There is no assumption that K itself has finite total rate.

The conclusions also hold with arbitrary auxiliary coordinates and random
predictable j, because only these compensators enter. An ordinary stopping
jump is included by the predictable factor 1_(s<=tau); a tagged stopping
jump is included in the tag sum.

## RLM2. One-tag moment theorem

For every 1<q<=2,

    E_P R_T^q <=(1+M)^(q-1).                            (RLM2.1)

In particular,

    E_P R_T^2=E_Q R_T<=1+M.                             (RLM2.2)

The bound is independent of J0 and T. Their finiteness is used for
construction and localization, not in the final constant.

Proof. Put beta=q-1 in (0,1], let S be the first tag, and write

    W_t=1_(S>t wedge tau) R_(t wedge tau)^beta.

Use the convention that W becomes zero at a tag, while an ordinary
untagged stopping jump leaves its post-jump R-value in W. Before stopping
and tagging, the Q-drift of W is

    R_-^beta { int K[(1+r)^beta-1]dw -beta J -J }.

The final -J is killing at the tag. Concavity gives
(1+r)^beta-1<=beta r, so this drift is at most -J R_-^beta.
After localization and passage to the limit,

    E_Q W_T+
      E_Q int_0^(T wedge tau) 1_(no previous tag) J_t R_(t-)^beta dt
        <=1.                                           (RLM2.3)

At the tag, the likelihood is R_S=R_(S-)(1+r_S(w)).
Its marked compensator therefore yields

    E_Q[1_(S<=tau) R_S^beta]
      <=(1+M)^beta
         E_Q int_0^(T wedge tau)
                  1_(no previous tag) J_t R_(t-)^beta dt.

As R is constant after its tag, combine this with (RLM2.3) and
(1+M)^beta>=1 to obtain

    E_Q R_T^beta
      <=E_Q W_T+(1+M)^beta intterm <=(1+M)^beta.

Finally E_Q R_T^beta=E_P R_T^(1+beta), proving (RLM2.1).
The nonnegative occupation integral passes by monotone convergence;
the terminal inequalities pass by Fatou. No estimate on an unbounded
solution energy was used.

At beta=1 the killed drift is exactly -J R. Thus the only inequality
in the moment bound is the pointwise bound on the tag factor 1+r.

## RLM3. Sharpness and a finite-rate diagnostic

Take a single event type with constant original rate K=J/M, added
rate j=J, and constant ratio r=M>0, disabled after the first tag.
Keep an independent uniform auxiliary mark as in RLM1.

Under Q, before the first tag, untagged jumps have rate J/M and the
tag has rate J. The no-tag expectation of R at time t is exp(-Jt).
The tag payout has factor 1+M. Hence the exact finite-horizon identity is

    E_P R_T^2
       =exp(-JT)+(1+M) int_0^T J exp(-Jt)dt
       =1+M(1-exp(-JT)).                                (RLM3.1)

As JT tends to infinity this approaches 1+M. Therefore the universal
constant in (RLM2.2) cannot be improved for this one-tag class.
This example also confirms that the naive exponential estimate in J0T
loses material one-tag structure.

## RLM4. Sequential stages

Suppose there are at most N sequential, nonoverlapping active stages.
Each stage has one tag at most, ends at its first tag or an ordinary
stopping rule, and satisfies (RLM1.1) with a deterministic bound M_k.
Stage starts and ends may be stopping times determined by the past.
All rates are finite for each member of the comparison family; neither
their bounds nor N must be uniform over that family.

Let R be the full likelihood, the product of the stage increments, and set

    A_N=product_(k=1)^N (1+M_k).

Then, for 1<q<=2,

    E_P R_T^q<=A_N^(q-1),       E_Q R_T<=A_N.             (RLM4.1)

Proof. Apply the one-stage result conditionally at each stage start.
For the last stage its conditional q-moment is at most (1+M_N)^(q-1).
Multiply by the prior likelihood to the q power, condition backward,
and iterate. An unstarted or zero-addition stage contributes one. An active
stage stopped without a tag still has a nontrivial likelihood increment
and uses the same one-stage moment bound. The conditional
reference law includes the same random past and stopping rules.
This is a fixed maximal stage-count theorem, not a theorem based only
on an expected number of arbitrarily overlapping reset streams.

For 0<=G<=1 with E_P G<=delta, Holder's inequality gives

    E_Q G<=min{1,sqrt(A_N delta)}.                       (RLM4.2)

The more general q-bound is (A_N delta)^((q-1)/q); among 1<q<=2,
q=2 is strongest when A_N delta<=1.

## RLM5. Actual solution energy with no logarithmic maximum-gap loss

Let g=f or 1-f along one original stopped comparison path, with 0<=g<=1,
initial value at most epsilon, and original drift b satisfying |b|<=eta.
Every approximation consistency error must be included in eta.
Put delta=epsilon+eta T<=1 and

    Y=sup_(0<=t<=T) g(t wedge tau,Z_(t wedge tau)).

Under P, g(t wedge tau)+eta(T-t wedge tau) is a nonnegative
supermartingale initially at most delta. Thus

    P(Y>a)<=min(1,delta/a),       0<a<=1,

and layer-cake integration gives

    E_P Y^4<=4delta/3.                                  (RLM5.1)

The sharper expression is (4delta-delta^4)/3.
Combining (RLM5.1) with (RLM4.1),

    E_Q Y^2<=b_N:=min{1,sqrt(4A_N delta/3)}.              (RLM5.2)

Under Q, split original jumps from the at-most-N added tags.
The stopped square identity reads

    E_Q g_tau^2-g_0^2
      =2 E_Q int_0^tau g b dt
       +E_Q int_0^tau Gamma_K(g)dt
       +E_Q sum_tags [g_after^2-g_before^2].

Both endpoint and every pre-tag square are bounded by Y^2.
There are at most N tags, including a tag at the common stop. Hence

    E_Q int_0^tau Gamma_K(f)dt <=(1+N)b_N+2eta T.

Also the marked compensator gives

    E_Q int_0^tau Gamma_j(f)dt
       =E_Q sum_tags |g_after-g_before|^2<=N b_N.

Consequently,

    E_Q int_0^tau Gamma_(K+j)(f)dt
                  <=(1+2N)b_N+2eta T.                  (RLM5.3)

All original residual jumps are present. These are genuine Q-energy
identities; no L2 estimate on the original energy is assumed.
Localize the square identity and pass its nonnegative energy terms by
monotone convergence; bounded values and finitely many tags control
the remaining terms. For a joint construction apply the result to
each coordinate, with its own number of tags and common A_N.

## RLM6. Retain a fixed-probability actual subrecord with linear costs

The full likelihood R is a nonnegative Q-submartingale. Indeed, before
stopping its Q-drift is

    R_- [int r(K+j)dw -J]=R_- int r j dw>=0.             (RLM6.1)

For a direct true-submartingale verification, the P martingale property
and the global L2 bound give, for s<=t,

    E_Q[R_t|F_s]=E_P[R_T R_t|F_s]/R_s
                =E_P[R_t^2|F_s]/R_s>=R_s.

The likelihood is strictly positive, and all displayed quantities are
integrable. Thus no local-submartingale uniform-integrability inference
is needed. After its final active stage the likelihood is constant.
The finite-stage moment theorem gives E_Q R_T<=A_N, so the maximal inequality yields

    Q(sup_(t<=T)R_t>L)<=A_N/L.                          (RLM6.2)

For any fixed epsilon_cap in (0,1), define the actual path event

    B={sup_(t<=T)R_t<=A_N/epsilon_cap}.

Then Q(B^c)<=epsilon_cap. For every nonnegative measurable path quantity F,
bounded or unbounded,

    E_Q[1_B F]
      =E_P[R_T 1_B F]
      <=(A_N/epsilon_cap) E_P F.                       (RLM6.3)

Thus one may discard at most epsilon_cap of actual successful records
and retain **linear** original-law endpoint-gap and original-Gamma-energy
bounds with multiplicative factor A_N/epsilon_cap. This is a restriction
of the actual Q law, not a new dynamics, and B may depend on the whole
history. No optional-stopping formula is asserted for the restricted law.

If an event Success has Q-probability at least c_success, choosing
epsilon_cap=c_success/2 leaves

    Q(Success intersect B)>=c_success/2.               (RLM6.4)

A simpler terminal restriction {R_T<=A_N/epsilon_cap} also suffices for
(RLM6.3)--(RLM6.4); the maximal version is useful when keeping prefix
records and controlling more than one stopped observation.

## RLM7. Final common-U trace under the retained actual subrecord

Use the product reference construction of SRE: two original physical
coordinates with independent driving jump measures, no simultaneous
coordinate jumps, and a common bounded comparison stop. Auxiliary tags
may depend predictably on the entire pair history. Suppose both paths
have near-extremal gaps at most delta in their stopped optional and square
identities. Allow the preceding
sequential steering stages in either coordinate. At the final stage only
the first coordinate is tagged and reset to a receiving density H(u).
Assume on the admitted pre-stop ranges

    j_final(t,v,u)=1_active h_l(t)H(u),
    h_l<=C/l,           H(u)<=C K_1(t,V_1,u).            (RLM7.1)

The tag is retained at stopping. Let S denote this final tag and U its
actual incoming velocity. Under Q, its unconditioned incoming law,
given the pre-tag state, is H. No such independence is claimed after
the restriction B.

Under the original marked law P the final tag intensity is

    K_0 j_final/(K_0+j_final) <=j_final.

Therefore its marked compensator and (RLM7.1) give

    E_P[1_Success |f(S,X_1,U)-f(S,X_1,V_1)|^2]
       <=(C/l) E_P int_0^tau Gamma_(K_1)(f)dt
       <=C delta/l.                                    (RLM7.2)

The last inequality is the original near-extremal square identity.
It is unaffected by the auxiliary P tagging flags, because under P all
physical coordinate generators remain original. The conditional law of
a P-tag's mark need not equal H; its domination by j_final is what is used.

Apply (RLM6.3) to the entire nonnegative trace quantity in (RLM7.2).
It follows that, on the SAME actual retained successful record,

    E_Q[1_(B intersect Success)
           |f(S,X_1,U)-f(S,X_1,V_1)|^2]
       <=C A_N delta/(epsilon_cap l).                  (RLM7.3)

Likewise original optional stopping at S (or the common endpoint if
there is no final tag) gives

    E_Q[1_(B intersect Success)
          {f(S,X_0,U)+1-f(S,X_1,V_1)}]
       <=C A_N delta/epsilon_cap.                      (RLM7.4)

Here the first path starts low and the second high. The P first-coordinate
tag is an actual original jump, so its post-jump value is covered by
optional stopping; no pre-jump optional-stopping shortcut is used.

Cauchy--Schwarz and total record mass at most one now give

    E_Q[1_(B intersect Success)
           {f(S,X_1,U)-f(S,X_0,U)}]
      >=Q(B intersect Success)
          -C A_N delta/epsilon_cap
          -C sqrt(A_N delta/(epsilon_cap l)).           (RLM7.5)

This retains the common physical clock, the same fresh incoming U, both
actual positions, and all original noise. The geometry must separately
supply |X_0-X_1|<=l and the success probability.

## RLM8. Polynomial strip scales become admissible

Suppose a separately proved steering construction supplies

    Q(Success)>=c_success>0,
    A_N<=C l^(-p),                                     (RLM8.1)

with fixed C,p independent of l and the approximation. Set
epsilon_cap=c_success/2 and choose

    l=delta^a,       0<a<1/(p+1).

Then both errors in (RLM7.5) tend to zero. Thus, after discarding at most
half the success mass, opposite near-extremal labels occur at a common
clock and common U with actual position distance at most delta^a.
A uniform translation estimate for these SAME retained records would
then close this comparison. That translation estimate is not supplied
by the likelihood theorem.

This improves the subpolynomial strip requirement obtained from a generic
relative-entropy inequality. It does not by itself close an Ishii
doubling-variables argument whose available near-extremal gap is only
of order the desired Holder exponent while its necessary spatial scale
is exponentially small in that exponent. Nor may a translation estimate
for the unweighted original record be silently applied to the
path-restricted record B.

