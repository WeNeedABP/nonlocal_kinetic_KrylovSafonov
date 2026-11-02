# A finite full-row weighted source has an actual forward clock and profile trace

Date: 2026-11-02. Author: /root/physical_response.
Status: complete auxiliary candidate; independent audit requested.
This extends FSC's ordinary-age construction to an infinite-activity source
with finite weighted mass. It does not presume a complete marked forward
birth-kernel construction, and it does not pay the remaining readout current.

## FWT1. One actual source with finite weighted mass

Use EPM's same actual kinetic law and its usual forward filtration. Let
mathcal N(dt,dw) be the original physical jump measure, with true incoming
compensator k(t,Z_(t-),w)nu(dw)dt. Keep every original small jump. Fix a
nonnegative deterministic Borel function omega(t,z_post,w) satisfying

 0<=omega(t,z_post,w)<=q_t(w)<=1,
 B:=Lambda int_0^T int q_t(w)nu(dw)dt<infinity.          (FWT1)

The envelope q is deterministic and B is a fixed finite number. Define

 A_t=int_(0,t] int omega(s,Z_s,w)mathcal N(ds,dw).       (FWT2)

This is an adapted purely discontinuous increasing process. It can count
infinitely many physical events, but its TOTAL WEIGHT is finite almost surely.
Its jumps lie in [0,1]. The weight at a genuine physical event is the actual
postphase value; in the forward compensator it is evaluated as
omega(t,Z_(t-)+(0,w),w), an ordinary predictable mark integrand.

The cumulative forward compensator of weighted mass is bounded pathwise by
the deterministic integral B. The jump exponential inequality on [0,1] gives

 E exp(a A_T)<=exp((exp(a)-1)B),        a>=0,            (FWT3)
 E A_T^2<=B+B^2.                                      (FWT4)

For FWT4, use A_t^2=2 int A_-dA+sum(Delta A)^2, bound the jump squares by A_T,
and compensate the first term. If c_t=Lambda int q_t nu, then
E A_t<=int_0^t c_sds and 2 int c_t int_0^t c_sds dt=B^2.
For FWT3, first truncate to a finite annulus and localize; the predictable
exponential cumulant is at most (exp(a)-1)B. Monotone convergence removes
the receiving cutoff. No truncation of the actual physical law occurs.

## FWT2. Reverse compensator and an exponential estimate

Use the one completed right-continuous reverse future filtration of EPM,
including honest source markings when present. Let

 J_r=A_T-A_((T-r)-),     0<=r<=T,
 D=the predictable reverse compensator of J.

J is a cadlag class-D increasing process. Its jumps are still in [0,1],
so Doob--Meyer supplies D. The weighted compensator calculation MSC4 gives

 exp((1-exp(-a))D_r-a J_r) a positive reverse supermartingale.

The predictable-atom check is part of that calculation: if m=Delta D,
then 0<=m<=1 and
E[exp(-a Delta J)|H_-]<=1-(1-exp(-a))m. The continuous compensator drift
has the same favorable inequality. Consequently

 E exp(D_T/4)<=sqrt(E 2^(A_T))<=exp(B/2).              (FWT5)

The elementary predictable-compensator moment argument also gives

 E D_T^2<=4 E A_T^2<=4(B+B^2).                         (FWT6)

Indeed D_T^2<=2 int D_r dD_r, the postvalue D_r is predictable, and
compensation followed by Holder yields ||D_T||_2<=2||A_T||_2, after
bounded predictable truncation. Both source and compensator have no atom
at any deterministic time: the original physical jump measure has dt
compensator, and E Delta D=E Delta J.

If a compatible marked reverse compensator Pi has already been constructed
as in MSC1, uniqueness additionally identifies

 dD_r=int omega(T-r,Z_(T-r),w)Pi(dr,dw).               (FWT7)

The proof below can instead use the scalar D just defined; it does not
require a full marked forward-clock theorem.

## FWT3. Ordinary-age projection gives a forward-adapted physical clock

Define the actual weighted tag and its ordinary state projection by

 T_h(t)=h^(-1) int_(0,t] exp(-(t-s)/h)dA_s,
 a_h(t,z)=E[T_h(t)|Z_t=z],
 C_h(t)=int_0^t a_h(s,Z_s)ds.                          (FWT8)

The future increments of A are functions of the actual future phase path:
the deterministic Borel weight reads each future physical mark and its
postphase. EPM's common future independence therefore gives
E[T_h(t)|strict marked future]=a_h(t,Z_t) at ordinary times. Infinite
weighted sums are justified by monotone approximation and FWT3.

The continuous history clock int_0^t T_h ds has terminal mass at most A_T.
The capped future-tail argument of UNC3 consequently applies unchanged:

 E C_h(T)^p<=p^p E A_T^p,       p>1.                   (FWT9)

For any H in L2 with reverse martingale M_r=E[H|H_r], the same compensated
stochastic Fubini calculation as FSC8 gives

 E[H(C_h(T)-C_h(T-r))]
  =E int_0^T [int_0^min(u,r) exp(-(u-s)/h)M_s ds/h] dD_u.

The inner average converges to M_(u-)1_(u<=r). Doob, FWT5 and dominated
convergence identify the limit with E[H D_r]. It follows at each actual
deterministic physical time, and in L2(dt dP), that

 C_h(t) -> C_t:=D_T-D_((T-t)-) weakly in L2.            (FWT10)

The reflected C is increasing and cadlag, C_0=0 and C_T=D_T. At every
deterministic t it is a weak limit of F_t-measurable variables; the closed
subspace argument and rational right approximation make it FORWARD adapted.
This is the important additional assertion: reverse predictability of D
alone would not imply it. C has no deterministic endpoint atom.

## FWT4. Exact source phase characteristic and actual continuations

The physical postphase characteristic is

 beta_omega(dt,dz)
   :=E[int omega(t,Z_t,w)delta_(t,Z_t)(dt,dz)mathcal N(dt,dw)]
    =E[delta_(t,Z_t)(dt,dz)dC_t].                      (FWT11)

To prove the trace, use the physical future average of a bounded continuous
phase test, exactly as in FSC3. It can first be paired with C_h by integration
by parts. Projection transfers it to T_h dt, whose actual exponential layers
approach each source event from its physical right. The infinite sum is
dominated by A_T, since the source weights are nonnegative and summable.
Then shrink the future average. This establishes the postphase convention
without testing a jumping phase path directly in weak clock convergence.

An independent exponential inverse level of A or C is an actual forward
stopping rule; its integrable level weight has mean E A_T or E C_T. At a
jump the level interval is assigned to the physical postphase. A single
initial coin mixing these two rules invokes EPM once. Its conditional
future is independent of the selected rule and level given time and phase.
After integrating the level weights, FWT11 therefore gives a common actual
future kernel on beta_omega. Every such future retains the original feedback
law and the same profile martingale. This supplies a legal born-path
representation for this ONE weighted full-row source.

No assertion is made that arbitrary weights can simultaneously be combined
into a universally perfected marked forward-clock family. The construction
above gives the exact selected weight needed in a concrete calculation.

## FWT5. Original-profile trace without a radial-count factor

Let M_t=U_alpha(t,Z_t) be the exact MRP/EPM profile martingale, with initial
binary label I, terminal squared error eta and terminal bounds

 d=E|clip_[0,1](M_T)-I|<=C alpha,
 ||dist(M_T,[0,1])||_2<=C alpha.

Both A and C are actual forward-adapted clocks. SCT's optional-clock identity
and FWT4--6 give immediately

 E int |M_t-I|d(A+C)_t
      <=3 sqrt(eta(B+B^2)).                            (FWT12)

There is a sharper sharp-family bound. By Cauchy--Schwarz and FWT3, FWT5,

 E exp((A_T+C_T)/8)
   <=exp(c_0 B),
 c_0=(exp(1/4)-1)/2+1/4.

SCT's bounded terminal-error/overshoot decomposition therefore yields

 E int |M_t-I|d(A+C)_t
  <=8d[log(1/d)+c_0 B]
       +3 ||dist(M_T,[0,1])||_2 sqrt(B+B^2)
  <=C alpha[log(e/alpha)+B+sqrt(B+B^2)].                (FWT13)

All original source weights are included. The bound depends on their one
finite norm B, not on a physical jump count or the number of radial bins.
For prelimit C_h, FWT9 only gives the uniform square-error bound analogous
to FWT12. No unproved exponential estimate for all C_h is used.

If the marked source colors b_N,b_C of MSC1 are available and F=clip U_alpha,
then conditional Jensen under their marked source measures gives

 int omega(t,z,w)[|b_N(t,z,w)-F(t,z)|
                  +|b_C(t,z,w)-F(t,z)|]d beta(t,z,w)
       <=E int |M_t-I|d(A+C)_t.                       (FWT14)

For the compensator color use FWT7 and then physical reflection; the absolute
binary error conditioned on (t,z,w) is b_C(1-F)+(1-b_C)F. This is bounded
by the right side through the actual adapted clock C. Thus the marked trace
bound does not presume a separate marked forward birth kernel.

## FWT6. Application and remaining limitation

For MSC's full-row score one may take omega=f^2, or its deterministic
envelope q_t(w)=min(1,C(r_v^(-1)+t r_x^(-1))^2 |w|^2). Then

 B<=C Lambda int_0^T (r_v^(-1)+t r_x^(-1))^sigma dt.

This is finite at each positive observation width for every dimension and
0<sigma<2. FWT gives an actual physical clock and original-U receiving trace
for that entire weighted source, while retaining all infinitely many small
physical jumps and arbitrary radial coefficient complexity.

It does not imply that the unweighted source mass is finite, that an
arbitrary first-power readout increment is source integrable when sigma>=1,
or that the canonical source posterior equals the ordinary noisy readout.
The signed receiving-source refitting term in MSC remains unpaid. The
purpose of the theorem is to make the weighted source's chronology, forward
adaptation, continuation and original-profile trace concrete and available
for that next calculation.

Sources: FSC7df7ac4fa129f15304f942725d401f7f0c3dc31b;
MSC5e68823e63cdee49a64cba532cc6e4f088ea1341, especially MSC4;
SCTe4b2ff76a8dc5ec5d4924ea71c3d232b20310503; MRP, EPM and UNC3.
