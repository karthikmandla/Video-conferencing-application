'use server';
import CallList2 from '@/components/call-list2';


const summarize = () => {
  return (
    <section className="flex size-full flex-col gap-10 text-white">
      <h1 className="text-3xl font-bold">rec Meeting</h1>

      <CallList2 type="recordings" />
    </section>
  );
};

export default summarize;
